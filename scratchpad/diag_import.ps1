$ErrorActionPreference = 'Continue'
$p = 'C:\Users\zohei\AppData\Local\Temp\boucle-loop-energysystemmodels.xml'

# 1. le XML est-il bien forme ?
try { $d = New-Object System.Xml.XmlDocument; $d.Load($p); 'XML bien forme : oui' } catch { 'XML : ' + $_.Exception.Message }

# 2. Windows accepte-t-il de l'importer (sans l'enregistrer) ?
try {
    $t = (Get-Content $p -Raw -Encoding Unicode) | Register-ScheduledTask -TaskName 'essai-import' -Force -ErrorAction Stop
    'import : OK'
    Unregister-ScheduledTask -TaskName 'essai-import' -Confirm:$false
} catch {
    'import : ECHEC'
    '   ' + $_.Exception.Message
    if ($_.Exception.InnerException) { '   interne : ' + $_.Exception.InnerException.Message }
}
