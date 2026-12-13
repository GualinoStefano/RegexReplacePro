# Firma digitale dei file .exe con il certificato "CN=Gualino" (autofirmato, nel profilo Windows
# dell'utente che compila: certmgr.msc > Personale > Certificati).
#   powershell -NoProfile -ExecutionPolicy Bypass -File tools\sign.ps1 file1.exe [file2.exe ...]
# Senza il certificato (altro PC, GitHub) avvisa e non firma: la compilazione continua.
# La marca temporale (DigiCert, gratuita: riceve solo l'impronta del file) tiene valida la firma
# anche dopo la scadenza del certificato; se il server non risponde si firma senza.
param([Parameter(ValueFromRemainingArguments = $true)][string[]]$Files)
$ErrorActionPreference = 'Stop'
$cert = Get-ChildItem Cert:\CurrentUser\My -CodeSigningCert |
    Where-Object { $_.Subject -like 'CN=Gualino*' -and $_.HasPrivateKey -and $_.NotAfter -gt (Get-Date) } |
    Sort-Object NotAfter -Descending | Select-Object -First 1
if (-not $cert) {
    Write-Host 'Firma saltata: certificato CN=Gualino non trovato in questo profilo Windows.'
    exit 0
}
foreach ($f in $Files) {
    $s = $null
    try {
        $s = Set-AuthenticodeSignature -FilePath $f -Certificate $cert -HashAlgorithm SHA256 -TimestampServer 'http://timestamp.digicert.com'
    } catch { $s = $null }
    if (-not $s -or -not $s.SignerCertificate) {
        $s = Set-AuthenticodeSignature -FilePath $f -Certificate $cert -HashAlgorithm SHA256
        Write-Host "  (senza marca temporale)"
    }
    if (-not $s.SignerCertificate) { Write-Host "ERRORE firmando $f : $($s.StatusMessage)"; exit 1 }
    Write-Host "Firmato: $f"
}
exit 0
