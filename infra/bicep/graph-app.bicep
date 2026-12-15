// =============================================================================================
// Trin 2: app-registreringen "rag-projekt-graph", så appen kan læse filer i OneDrive via Microsoft Graph.
//
// En app-registrering er ikke en Azure-resource. Den ligger i Entra ID (kataloget med brugere og apps), og
// derfor bruger filen Microsoft Graph-udvidelsen til Bicep (se bicepconfig.json). Den køres for sig:
//   az deployment group what-if --resource-group rag-projekt --template-file graph-app.bicep
//
// Ingen client secret: appen er en "public client" og logger ind som brugeren med en kode i browseren.
// =============================================================================================

extension microsoftGraphV1

// Microsoft Graphs eget app-id og id'et på rettigheden Files.Read. De er ens i alle kataloger
var graphAppId = '00000003-0000-0000-c000-000000000000'
var filesRead = '10465720-29dd-4523-a11a-6a75c743c9d9'

resource app 'Microsoft.Graph/applications@v1.0' = {
  uniqueName: 'rag-projekt-graph' // Bicep finder appen igen på dette navn, så den ikke oprettes to gange
  displayName: 'rag-projekt-graph'
  signInAudience: 'PersonalMicrosoftAccount' // portalen: "Personal accounts only"
  isFallbackPublicClient: true // portalen: Authentication → Settings → "Allow public client flows"
  api: {
    requestedAccessTokenVersion: 2 // kræves, når private konti må logge ind
  }
  requiredResourceAccess: [
    {
      resourceAppId: graphAppId
      resourceAccess: [
        {
          id: filesRead
          type: 'Scope' // Scope = delegeret: appen handler som brugeren. 'Role' ville være uden bruger
        }
      ]
    }
  ]
}

output graphClientId string = app.appId // skrives i .env som GRAPH_CLIENT_ID
