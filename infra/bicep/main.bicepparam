// Værdierne til main.bicep. Repoet er offentligt, så id og mail hentes fra miljøvariabler i stedet for at stå her.
// Sæt dem først i PowerShell, fx:  $env:KEY_VAULT_NAVN = "..."; $env:MIT_OBJECT_ID = "..."; $env:ALARM_MAIL = "..."; $env:SOEGE_NAVN = "..."; $env:SERVICEBUS_NAVN = "..."
using 'main.bicep'

param keyVaultNavn = readEnvironmentVariable('KEY_VAULT_NAVN')
param minObjectId = readEnvironmentVariable('MIT_OBJECT_ID')
param alarmMail = readEnvironmentVariable('ALARM_MAIL')
param soegeNavn = readEnvironmentVariable('SOEGE_NAVN')
param serviceBusNavn = readEnvironmentVariable('SERVICEBUS_NAVN')
