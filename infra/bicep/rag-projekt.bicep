// Det, der ligger i resource groupen rag-projekt. Kaldes fra main.bicep.
// Nye trin tilføjes her, når de er sat op i portalen og testet.

param location string
param keyVaultNavn string
param minObjectId string
param alarmMail string

// =============================================================================================
// Trin 1: Key Vault med de to nøgler (OPENROUTER-API-KEY og MCP-TOKEN)
// =============================================================================================
resource noegler 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: keyVaultNavn
  location: location
  properties: {
    tenantId: tenant().tenantId // det Entra ID-katalog, der styrer, hvem der må logge ind
    sku: {
      family: 'A'
      name: 'standard' // Premium er kun nødvendig til nøgler i hardware (HSM)
    }
    enableRbacAuthorization: true // adgang styres med roller (RBAC), ikke med de ældre "access policies"
    enableSoftDelete: true
    softDeleteRetentionInDays: 90 // en slettet secret kan hentes tilbage i 90 dage
    // enablePurgeProtection: true  // i drift: ingen kan slette for altid, før de 90 dage er gået.
    //                              // Kan ikke slås fra igen, så den er ikke slået til i en demo
    publicNetworkAccess: 'Enabled' // demo: kan nås fra internettet, men kræver login og en rolle
    networkAcls: {
      defaultAction: 'Allow' // i drift: 'Deny' og et private endpoint, så den kun kan nås fra jeres netværk
      bypass: 'None'
    }
  }
}

// Rollerne har faste id'er i hele Azure. Navnet står ved siden af, så man kan læse det
var secretsOfficer = 'b86a8fe4-44ce-4948-aee5-eccb2c155cd7' // Key Vault Secrets Officer: oprette, ændre og læse secrets
// var secretsUser  = '4633458b-17de-408a-b874-0445c86b69e6' // Key Vault Secrets User: kun læse. Nok til en app i drift

// Ejer af subscriptionen er ikke nok til at læse indholdet af en vault med RBAC.
// Derfor fik jeg denne rolle, men kun på denne ene vault (scope), ikke på hele subscriptionen
resource migSecretsOfficer 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(noegler.id, minObjectId, secretsOfficer) // id'et skal være et GUID; guid() laver det samme hver gang
  scope: noegler
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', secretsOfficer)
    principalId: minObjectId
    principalType: 'User'
  }
}

// De to secrets står IKKE her. En secret i Bicep skal have sin værdi med, og så ender nøglen i deployment-
// historikken. Værdierne er sat i hånden i portalen. I en pipeline ville de komme fra et sikkert sted (fx
// GitHub secrets) som @secure() param, og kun navnene stå i koden: OPENROUTER-API-KEY og MCP-TOKEN.

// =============================================================================================
// Budget: en mail, når forbruget i resource groupen passerer 90 % af 300 kr. på en måned.
// En alarm stopper IKKE forbruget. Det skal man selv gøre
// =============================================================================================
resource budget 'Microsoft.Consumption/budgets@2023-11-01' = {
  name: 'budget-rag-projekt'
  properties: {
    category: 'Cost'
    amount: 300 // i subscriptionens valuta (DKK)
    timeGrain: 'Monthly'
    timePeriod: {
      startDate: '2026-12-01' // skal være den 1. i en måned
      endDate: '2028-11-30'
    }
    notifications: {
      faktisk_over_90_procent: {
        enabled: true
        operator: 'GreaterThan'
        threshold: 90
        thresholdType: 'Actual' // 'Forecasted' ville advare, før pengene er brugt
        contactEmails: [alarmMail]
      }
    }
  }
}

// =============================================================================================
// Trin 2: Microsoft Graph kræver ingen Azure-resource. Kun en app-registrering, og den ligger i Entra ID.
// Se graph-app.bicep. Mappen i OneDrive er ikke Azure og kan ikke beskrives i Bicep
// =============================================================================================

output keyVaultNavn string = noegler.name
