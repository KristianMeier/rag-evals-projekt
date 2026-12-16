// Det, der ligger i resource groupen rag-projekt. Kaldes fra main.bicep.
// Nye trin tilføjes her, når de er sat op i portalen og testet.

param location string
param keyVaultNavn string
param minObjectId string
param alarmMail string

@description('Navnet på søgetjenesten (Azure AI Search). Skal være unikt i hele Azure')
param soegeNavn string

@description('Navnet på Service Bus-namespacet. Skal være unikt i hele Azure og 6-50 tegn')
param serviceBusNavn string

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

// =============================================================================================
// Trin 3: Azure AI Search (i portalen hedder den nu "Foundry IQ (Azure AI Search)")
// Kun søgemotoren skifter: rækkerne og bge-m3-vektorerne kopieres fra SQLite. Indekserne (helpdesk-sager og
// iso-procedure) er ikke en Azure-resource, men data i tjenesten. De oprettes af indlaesning/azure_search.py
// =============================================================================================
resource soegning 'Microsoft.Search/searchServices@2025-05-01' = {
  name: soegeNavn
  location: location
  sku: {
    name: 'free' // 0 kr.: 50 MB og 3 indekser, ingen SLA. Kun én Free pr. subscription. I drift mindst 'basic'
  }
  properties: {
    replicaCount: 1 // kopier af indekset til flere samtidige søgninger. Free har altid 1
    partitionCount: 1 // dele af lageret. Free har altid 1
    hostingMode: 'Default'
    // portalen: Security + networking → Keys → "Role-based access control".
    // API-nøgler slået fra: kun login med en rolle virker, så ingen nøgle kan blive lækket
    disableLocalAuth: true
    publicNetworkAccess: 'enabled' // Free kan ikke have firewall eller private endpoint. I drift: 'disabled'
  }
}

// Ejer af subscriptionen giver ikke adgang til indholdet. To roller, kun på denne søgetjeneste:
var searchServiceContributor = '7ca78c08-252a-4471-8644-bb5ff32d4ba0' // oprette og ændre indekser
var searchIndexDataContributor = '8ebe5a00-799e-43f5-93ac-243d3dce84a7' // lægge dokumenter ind og søge
// var searchIndexDataReader  = '1407120a-92aa-4202-b7e9-c0e197c71c8f' // kun søge. Nok til en app i drift

resource migSoegeTjeneste 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(soegning.id, minObjectId, searchServiceContributor)
  scope: soegning
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', searchServiceContributor)
    principalId: minObjectId
    principalType: 'User'
  }
}

resource migSoegeData 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(soegning.id, minObjectId, searchIndexDataContributor)
  scope: soegning
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', searchIndexDataContributor)
    principalId: minObjectId
    principalType: 'User'
  }
}

// =============================================================================================
// Trin 4: Application Insights. Appen sender ét trace pr. spørgsmål med OpenTelemetry (faelles/telemetri.py)
// Oprettet med Azure CLI 15-12-2026 på brugerens ønske (ikke i portalen som de andre)
// =============================================================================================

// Log Analytics workspace: databasen, som Application Insights gemmer sine data i (tabellerne AppRequests og
// AppDependencies). Man søger i den med KQL
resource logWorkspace 'Microsoft.OperationalInsights/workspaces@2023-09-01' = {
  name: 'log-rag-projekt'
  location: location
  properties: {
    sku: {
      name: 'PerGB2018' // betal pr. GB. De første 5 GB om måneden er gratis, derefter ca. 20 kr. pr. GB
    }
    retentionInDays: 30 // 31 dage er gratis
    workspaceCapping: {
      dailyQuotaGb: json('0.1') // dagligt loft: stopper indsamlingen ved 0,1 GB, så en fejl ikke kan blive dyr
    }
  }
}

resource appInsights 'Microsoft.Insights/components@2020-02-02' = {
  name: 'appi-rag-projekt'
  location: location
  kind: 'web'
  properties: {
    Application_Type: 'web'
    WorkspaceResourceId: logWorkspace.id // "workspace-based": data ligger i workspacet ovenfor
    IngestionMode: 'LogAnalytics'
    // Nøgle-login slået fra: Azure tager kun imod data fra et login med rollen nedenfor. Connection string
    // siger så kun, HVOR data skal hen, og giver ingen adgang alene
    DisableLocalAuth: true
  }
}

// Rollen hedder "Metrics", men den gælder al telemetri. I drift får appens managed identity den, ikke en person
var monitoringMetricsPublisher = '3913510d-42f4-4e42-8a64-420c390055eb'

resource migTelemetri 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(appInsights.id, minObjectId, monitoringMetricsPublisher)
  scope: appInsights
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', monitoringMetricsPublisher)
    principalId: minObjectId
    principalType: 'User'
  }
}

// Microsoft.Insights skulle først slås til på subscriptionen ("resource provider"). Portalen gør det af sig selv;
// med CLI var det: az provider register --namespace Microsoft.Insights

// =============================================================================================
// Online evals: beskedkøen i Azure Service Bus (samme rolle som RabbitMQ lokalt, se faelles/koe/servicebus.py)
//
// Oprettet med Azure CLI (efter aftale, 16-12-2026), ikke i portalen. Kommandoerne var:
//   az provider register -n Microsoft.ServiceBus --wait
//   az servicebus namespace create -g rag-projekt -n <navn> -l swedencentral --sku Basic --disable-local-auth true --minimum-tls-version 1.2
//   az servicebus queue create -g rag-projekt --namespace-name <navn> -n online-eval --max-delivery-count 10 --lock-duration PT5M
//       --default-message-time-to-live P14D --enable-dead-lettering-on-message-expiration true --max-size 1024
//   az role assignment create --assignee-object-id <dig> --assignee-principal-type User --role "Azure Service Bus Data Owner" --scope <namespacets id>
// =============================================================================================
resource serviceBus 'Microsoft.ServiceBus/namespaces@2024-01-01' = {
  name: serviceBusNavn
  location: location
  sku: {
    name: 'Basic' // kun køer, ingen topics. 0,05 USD pr. million operationer og ingen fast pris (Standard: ca. 10 USD/md.)
    tier: 'Basic'
  }
  properties: {
    disableLocalAuth: true // ingen SAS-nøgler (connection strings): kun Microsoft Entra ID og roller. Virker også i Basic
    minimumTlsVersion: '1.2'
    publicNetworkAccess: 'Enabled' // demo. I drift: private endpoint (kræver Premium)
  }
}

resource onlineEvalKoe 'Microsoft.ServiceBus/namespaces/queues@2024-01-01' = {
  parent: serviceBus
  name: 'online-eval'
  properties: {
    // Sikkerhedsnet: efter 10 leveringer flytter Service Bus selv beskeden til dead-letter-køen
    // ("online-eval/$DeadLetterQueue", som altid findes). Workeren gør det selv efter 5 forsøg
    maxDeliveryCount: 10
    lockDuration: 'PT5M' // så længe en modtaget besked er låst for andre. Højst 5 min. Workeren fornyer låsen selv
    defaultMessageTimeToLive: 'P14D' // en ubehandlet besked udløber efter 14 dage (højeste værdi i Basic)
    deadLetteringOnMessageExpiration: true // udløbne beskeder havner i dead-letter-køen i stedet for at forsvinde
    maxSizeInMegabytes: 1024
    // requiresDuplicateDetection og requiresSession findes ikke i Basic. Dubletter klarer workeren (idempotens)
  }
}

// Data Owner: sende, modtage og læse antal beskeder (administrations-API'et). I drift ville backenden kun få
// "Azure Service Bus Data Sender" og workeren "Data Receiver", hver med sin managed identity
var serviceBusDataOwner = '090c5cfd-751d-490a-894a-3ce6f1109419'

resource migServiceBus 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(serviceBus.id, minObjectId, serviceBusDataOwner)
  scope: serviceBus
  properties: {
    roleDefinitionId: subscriptionResourceId('Microsoft.Authorization/roleDefinitions', serviceBusDataOwner)
    principalId: minObjectId
    principalType: 'User'
  }
}

output keyVaultNavn string = noegler.name
output soegeNavn string = soegning.name
// Connection string skrives i .env som APPLICATIONINSIGHTS_CONNECTION_STRING
output appInsightsConnectionString string = appInsights.properties.ConnectionString
output serviceBusNavn string = serviceBus.name // skrives i .env som AZURE_SERVICEBUS_NAVN
