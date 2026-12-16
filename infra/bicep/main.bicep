// =============================================================================================
// Azure-opsætningen til rag-projekt, beskrevet i Bicep (Microsofts eget sprog til infrastruktur som kode).
//
// VIGTIGT: Alt her er klikket op i hånden i portalen. Filerne er en beskrivelse af det, og de er IKKE kørt
// mod Azure. De er skrevet ud fra det, "az ... show" viser, så de passer med det, der findes nu.
//
// Sådan læses Bicep:
//   param      en værdi, der gives udefra (se main.bicepparam)
//   resource   noget, der skal findes i Azure. Bicep sammenligner med det, der er, og laver kun forskellen
//   module     en anden .bicep-fil, der køres med sit eget "scope" (hvor i hierarkiet den hører til)
//   output     en værdi, der vises bagefter, fx et navn, der skal skrives i .env
//
// Hierarkiet: subscription → resource group → resources. Denne fil starter på subscription-niveau, fordi
// en resource group skal oprettes i en subscription. Resten ligger i rag-projekt.bicep.
//
// Tjek uden at ændre noget (what-if viser, hvad der VILLE ske):
//   az deployment sub what-if --location swedencentral --template-file main.bicep --parameters main.bicepparam
// =============================================================================================

targetScope = 'subscription'

@description('Hvor alt ligger. Sweden Central er tæt på og har alle de tjenester, projektet bruger')
param location string = 'swedencentral'

@description('Navnet på Key Vault. Skal være unikt i hele Azure og 3-24 tegn')
param keyVaultNavn string

@description('Object ID på den, der skal kunne oprette og læse secrets (dig). Portalen: Entra ID → Users → dig')
param minObjectId string

@description('Hvem budget-alarmen sendes til')
param alarmMail string

@description('Navnet på søgetjenesten (Azure AI Search). Skal være unikt i hele Azure')
param soegeNavn string

@description('Navnet på Service Bus-namespacet (beskedkøen til online evals). Skal være unikt i hele Azure')
param serviceBusNavn string

// ---------------------------------------------------------------------------------------------
// Resource group: "mappen", som alt i projektet ligger i. Slettes den, forsvinder alt indhold med den
// ---------------------------------------------------------------------------------------------
resource rg 'Microsoft.Resources/resourceGroups@2024-03-01' = {
  name: 'rag-projekt'
  location: location
}

// Alt inde i resource groupen. "scope: rg" betyder, at modulet køres i den
module indhold 'rag-projekt.bicep' = {
  name: 'rag-projekt-indhold'
  scope: rg
  params: {
    location: location
    keyVaultNavn: keyVaultNavn
    minObjectId: minObjectId
    alarmMail: alarmMail
    soegeNavn: soegeNavn
    serviceBusNavn: serviceBusNavn
  }
}

output keyVaultNavn string = indhold.outputs.keyVaultNavn // skrives i .env som AZURE_KEY_VAULT_NAVN
output soegeNavn string = indhold.outputs.soegeNavn // skrives i .env som AZURE_SEARCH_NAVN
output serviceBusNavn string = indhold.outputs.serviceBusNavn // skrives i .env som AZURE_SERVICEBUS_NAVN
