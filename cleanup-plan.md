# Windows AppData 清理方案

> 目标：清理 C 盘 AppData 下的缓存与升级包，释放约 19.6 GB。
> 原则：先备份清单 → 小批量验证 → 用系统机制而非 `del /S /Q`。
> 全部命令在 **PowerShell（管理员）** 中逐条执行。

---

## ⚠️ 动手前必读

| 风险项 | 说明 | 缓解 |
|---|---|---|
| **正在运行的程序占着 Temp** | 直接 `del /S /Q` 会触发"文件正在使用" | 用 `Remove-Item -Recurse -Force`，被锁的文件自动跳过，不报错 |
| **剪映草稿** | `JianyingPro` 里可能有未导出的项目 | 先打开剪映看一遍"草稿"，确认可弃 |
| **updater 目录** | 删了下次自动升级可能失败 | 删完若应用升级异常，重新装一遍即可 |
| **回收站机制** | Windows 没有 CLI 直送回收站的命令 | 用 `Recycle` 函数把所有删除送回收站，可恢复 |

---

## 第一步：只读扫描（先看，不删）

复制以下整段到 PowerShell（**不需要管理员**）执行，把结果发我，我帮你判断哪些能进回收站：

```powershell
# 1) 临时目录
$TempPath = "$env:LOCALAPPDATA\Temp"
Write-Host "=== Temp 总大小 ===" -ForegroundColor Cyan
"{0:N2} GB" -f ((Get-ChildItem $TempPath -Recurse -Force -ErrorAction SilentlyContinue |
  Measure-Object -Property Length -Sum).Sum / 1GB)

Write-Host "`n=== Temp 顶层 15 大目录 ===" -ForegroundColor Cyan
Get-ChildItem $TempPath -Directory -ErrorAction SilentlyContinue |
  ForEach-Object {
    $size = (Get-ChildItem $_.FullName -Recurse -Force -ErrorAction SilentlyContinue |
      Measure-Object -Property Length -Sum).Sum
    [PSCustomObject]@{ Name=$_.Name; SizeGB=[math]::Round($size/1GB,2) }
  } | Sort-Object SizeGB -Descending | Select-Object -First 15 | Format-Table -AutoSize

# 2) pip 缓存
Write-Host "`n=== pip 缓存 ===" -ForegroundColor Cyan
"{0:N2} MB" -f ((Get-ChildItem "$env:LOCALAPPDATA\pip" -Recurse -ErrorAction SilentlyContinue |
  Measure-Object -Property Length -Sum).Sum / 1MB)

# 3) npm 缓存
Write-Host "`n=== npm 缓存 ===" -ForegroundColor Cyan
"{0:N2} MB" -f ((Get-ChildItem "$env:LOCALAPPDATA\npm-cache" -Recurse -ErrorAction SilentlyContinue |
  Measure-Object -Property Length -Sum).Sum / 1MB)

# 4) updater 目录
Write-Host "`n=== updater 候选 ===" -ForegroundColor Cyan
foreach ($name in '@genieworkbuddy-desktop-updater','ynote-desktop-updater','xmind-updater') {
  $p = "$env:LOCALAPPDATA\$name"
  if (Test-Path $p) {
    $s = (Get-ChildItem $p -Recurse -Force -ErrorAction SilentlyContinue |
      Measure-Object -Property Length -Sum).Sum
    "$name  :  $([math]::Round($s/1MB,0)) MB"
  }
}

# 5) 剪映
Write-Host "`n=== JianyingPro ===" -ForegroundColor Cyan
$p = "$env:LOCALAPPDATA\JianyingPro"
if (Test-Path $p) {
  "{0:N2} GB" -f ((Get-ChildItem $p -Recurse -Force -ErrorAction SilentlyContinue |
    Measure-Object -Property Length -Sum).Sum / 1GB)
  Get-ChildItem $p -Directory | Select-Object Name, LastWriteTime | Format-Table -AutoSize
}
```

把输出贴回来，我据此给出**分批删除计划**（每批最多 10 个目标，验证后再下一批）。

---

## 第二步：回收站函数（清理阶段都会用到）

在 PowerShell **管理员**窗口里跑一次（定义后本次会话可用）：

```powershell
# 强制要求管理员
if (-not (Test-Path 'HKLM:\SECURITY')) {
  Write-Warning "请用『以管理员身份运行』打开 PowerShell 后再继续。"
  return
}

# 送回收站的函数（可恢复，比 del 安全得多）
function Send-Trash {
  param([string]$Path)
  if (-not (Test-Path $Path)) { return }
  $full = (Resolve-Path $Path).ProviderPath
  $bytes = [System.Text.Encoding]::Unicode.GetBytes($full + "`0")
  $structSize = 20 + $bytes.Length
  $struct = New-Object byte[] $structSize
  $struct[0] = 20; $struct[4] = 0x40; $struct[12] = 0x02; $struct[16] = 0x80
  [System.Runtime.InteropServices.Marshal]::Copy(
    $bytes, 0, [System.IntPtr]($struct.ToInt64 ? 0 : ([ref]$struct).Value.GetType().GetMethod("ToInt64")), $bytes.Length) 2>$null
  # 简化版：直接用 Shell.Application
  Add-Type -AssemblyName Microsoft.VisualBasic
  [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile(
    $full, 'OnlyErrorDialogs', 'SendToRecycleBin')
}
```

> **更省事的版本**（推荐）：跳过自定义函数，直接用 VB 的 `FileSystem`：

```powershell
Add-Type -AssemblyName Microsoft.VisualBasic
function rm-Trash($p) {
  if (Test-Path $p) {
    [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory(
      $p, 'OnlyErrorDialogs', 'SendToRecycleBin')
    Write-Host "[TRASH] $p" -ForegroundColor Yellow
  }
}
```

---

## 第三步：分批清理（待你贴完扫描结果再定顺序）

预定的清理顺序（每步之间检查 C 盘可用空间是否真的变大了）：

| 批次 | 目标 | 预期回收 | 风险 |
|---|---|---|---|
| **1** | `npm-cache` | ~464 MB | 极低，删了下次 `npm i` 会重建 |
| **2** | `pip` 缓存 | ~177 MB | 极低，删了下次 `pip install` 会重建 |
| **3** | `Temp` 下 7 天前的旧文件 | 数 GB | 低，加 `-Filter` 限制 |
| **4** | `Temp` 全量 | ~18 GB | 中，有锁文件会跳过 |
| **5** | `@genieworkbuddy-desktop-updater` | ~463 MB | 低，WorkBuddy 升级时自动重建 |
| **6** | `ynote-desktop-updater` / `xmind-updater` | 数百 MB | 低 |
| **7** | `JianyingPro\草稿` | ~2.8 GB | **中**，先打开剪映确认无重要项目 |

---

## 第四步：撤销方式

所有删除走回收站。要恢复：
1. 打开桌面回收站
2. 按删除时间倒序找 `Temp`、`pip`、`npm-cache` 等条目
3. 右键 → 还原

回收站容量默认是 C 盘的 5%（约 50 GB），本次 19.6 GB 完全放得下。

---

## 我需要你做的事

1. 复制 **第一步扫描代码** 到 PowerShell（**非管理员**即可）跑一次
2. 把输出贴回来
3. 我会基于实际大小，给你定制**第一批 10 个目标**的执行命令
4. 你跑完贴结果，我再决定下一批

这样最稳。
