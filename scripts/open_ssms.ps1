$ErrorActionPreference = "Stop"
$client = Join-Path $env:ProgramFiles 'Microsoft SQL Server Management Studio 22\Release\Common7\IDE\SSMS.exe'
$diagnostic = Join-Path $PSScriptRoot 'connection.sql'
$instance = if ($env:SIRIUS_INSTANCE) { $env:SIRIUS_INSTANCE } else { 'SQLEXPRESS02' }
if ($instance -notmatch '^[a-zA-Z0-9_]{1,16}$') { throw 'Invalid local instance' }
$server = "lpc:.\$instance"
sqlcmd -S $server -E -b -l 5 -d SiriusCommerce -Q "IF NOT EXISTS(SELECT 1 FROM sys.extended_properties WHERE class=0 AND name='SiriusMastery' AND CAST(value AS nvarchar(80))='Phase1-SiriusCommerce') OR DATABASEPROPERTYEX(DB_NAME(),'Updateability')<>'READ_ONLY' THROW 51000,'Expected sealed SQL Mastery baseline',1;"
if ($LASTEXITCODE -ne 0) { throw 'Baseline preflight failed' }
Start-Process -FilePath $client -ArgumentList ('"'+$diagnostic+'" -S '+$server+' -d SiriusCommerce -C -nosplash')
