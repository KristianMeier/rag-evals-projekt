@echo off
rem Logger ind i Azure i din browser, saa containeren kan hente noegler i Key Vault. Koer den i projektmappen.
rem Loginnet gemmes i %USERPROFILE%\.azure-rag-projekt, adskilt fra dit almindelige az-login og uden for git.
rem Det er ikke krypteret, for containeren (Linux) kan ikke laese Windows-krypteringen. Del aldrig mappen.
setlocal
set "AZURE_CONFIG_DIR=%USERPROFILE%\.azure-rag-projekt"
set "TENANT="
for /f "tokens=2 delims==" %%t in ('findstr /b "AZURE_TENANT_ID=" "%~dp0.env"') do set "TENANT=%%t"
if not defined TENANT (echo AZURE_TENANT_ID mangler i .env & exit /b 1)
call az config set core.encrypt_token_cache=false core.enable_broker_on_windows=false core.login_experience_v2=off --only-show-errors
call az login --tenant %TENANT% --output table
