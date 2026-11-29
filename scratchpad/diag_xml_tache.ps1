$ErrorActionPreference = 'Stop'
. 'A:\OneDrive\_Github_\EnergySystemModels\tools\creneaux-utc.ps1'

# On reproduit le XML exact de Register-LoopTask sans l'enregistrer.
$exe = 'powershell.exe'
$argument = '-NoProfile -WindowStyle Hidden -ExecutionPolicy Bypass -File "x.ps1" '
$xml = @"
<?xml version="1.0" encoding="UTF-16"?><Task version="1.4" xmlns="http://schemas.microsoft.com/windows/2004/02/mit/task">
  <RegistrationInfo>
    <Description>test</Description>
  </RegistrationInfo>
  <Triggers>
$(New-DeclencheursUtc -Jours 1, 2, 3, 4, 5)
    <LogonTrigger><Enabled>true</Enabled></LogonTrigger>
  </Triggers>
  <Principals>
    <Principal id="Author">
      <UserId>$env:USERDOMAIN\$env:USERNAME</UserId>
      <LogonType>InteractiveToken</LogonType>
      <RunLevel>LeastPrivilege</RunLevel>
    </Principal>
  </Principals>
  <Settings>
    <MultipleInstancesPolicy>IgnoreNew</MultipleInstancesPolicy>
    <DisallowStartIfOnBatteries>false</DisallowStartIfOnBatteries>
    <StopIfGoingOnBatteries>false</StopIfGoingOnBatteries>
    <StartWhenAvailable>true</StartWhenAvailable>
    <ExecutionTimeLimit>PT6H</ExecutionTimeLimit>
    <Enabled>true</Enabled>
  </Settings>
  <Actions Context="Author">
    <Exec>
      <Command>$exe</Command>
      <Arguments>$argument</Arguments>
    </Exec>
  </Actions>
</Task>
"@

$cible = 'a:\OneDrive\_Github_\EnergySystemModels-fr\scratchpad\tache_test.xml'
[IO.File]::WriteAllText($cible, $xml, [Text.Encoding]::Unicode)
'taille : ' + (Get-Item $cible).Length
'--- validation XML :'
try { [xml]$doc = Get-Content $cible -Raw -Encoding Unicode; '   XML bien forme, ' + $doc.Task.Triggers.ChildNodes.Count + ' declencheurs' }
catch { '   ERREUR : ' + $_.Exception.Message }
'--- extrait lignes 8-14 :'
(Get-Content $cible -Encoding Unicode | Select-Object -Skip 7 -First 7) | ForEach-Object { '   [' + $_ + ']' }
