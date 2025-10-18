# Conversor EPUB↔PDF — Guia de empacotamento

Este projeto contém um conversor EPUB↔PDF com interface PySide6. Este README descreve como construir e empacotar localmente no Linux e como gerar pacotes multiplataforma usando GitHub Actions.

## Requisitos
- Python 3.10+ (venv de desenvolvimento sugerido: `.epub2pdf`)
- Dependências nativas do WeasyPrint (ex.: Debian/Ubuntu)

Dependências nativas do WeasyPrint (Linux Debian/Ubuntu):

```bash
sudo apt-get install -y libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev libxml2 libxslt1.1
```

## Empacotamento local (Linux)

1. Ative o venv (se estiver usando `.epub2pdf`):

```bash
source .epub2pdf/bin/activate
```

2. Instale os requisitos de build (PyInstaller):

```bash
pip install pyinstaller
```

3. Gere um executável single-file:

```bash
./build.sh --target linux --format onefile
```

## Builds multiplataforma

Não é possível gerar executáveis nativos do Windows ou macOS a partir de uma máquina Linux com PyInstaller. Para builds multiplataforma, use o workflow do GitHub Actions que roda em runners para cada SO — acione via push de tag ou manualmente (`.github/workflows/release.yml`).

## Workflow de CI

- `.github/workflows/release.yml` compila artefatos para Linux/macOS/Windows nos runners hospedados pelo GitHub e faz o upload dos artefatos.

## Opções de empacotamento

- `--format onefile` — executável único (PyInstaller `--onefile`).
- `--format onedir` — diretório com dependências.

## Observações por plataforma

Windows (NSIS)
- O workflow gera um executável single-file e, em seguida, cria um instalador NSIS.
- Para produção, estenda o script NSIS com ícones, atalhos, entradas de registro e assinatura de código.

macOS (DMG)
- O workflow produz um DMG compactado contendo o executável `epub2pdf`.
- Para apps GUI prefira embalar em `.app`, assinar e notarizar (requer conta Apple Developer).

## Lembrete sobre dependências do WeasyPrint

WeasyPrint depende de bibliotecas nativas (cairo, pango, gdk-pixbuf, libffi, libxml2, libxslt). No macOS/Windows essas libs costumam vir nas wheels do WeasyPrint; no Linux, garanta que as máquinas alvo tenham os pacotes instalados (ex.: comando acima).

Se precisar de binários totalmente autocontidos, considere:
- Construir dentro de um container Docker e empacotar as libs C junto ao executável.
- Usar canais de empacotamento específicos da plataforma (MSI/NSIS no Windows com DLLs empacotadas, PKG no macOS com dylibs).

## Boas práticas de instalador e assinatura

Windows (NSIS)
- Template básico: `scripts/windows/installer.nsi` — cria atalhos no Menu Iniciar e registra o desinstalador.
- Adicione um arquivo `.ico` em `assets/` e inclua no instalador.
- Assine o instalador para confiança do usuário. Em CI, armazene os segredos: `WINDOWS_SIGN_CERT` (PFX em base64) e `WINDOWS_SIGN_PASS`.
  Exemplo de fluxo:
  1. Adicionar segredos: `WINDOWS_SIGN_CERT`, `WINDOWS_SIGN_PASS`.
  2. No job Windows: decodificar o .pfx, instalar `osslsigncode` ou usar `signtool` e assinar o `.exe` e o instalador.

macOS (.app + DMG)
- Crie um bundle `.app` (script em `scripts/macos/build_dmg.sh`). Coloque `icon.icns` em `assets/`.
- Assine e notarize o `.app` com credenciais Apple. Segredos de CI sugeridos: `MACOS_SIGN_IDENTITY`, `MACOS_NOTARIZE_USER`, `MACOS_NOTARIZE_PASS` (ou chave/API).
  Fluxo típico:
  1. `codesign --options runtime --sign "${MACOS_SIGN_IDENTITY}" MyApp.app`
  2. `xcrun notarytool submit MyApp.dmg --apple-id ${MACOS_NOTARIZE_USER} --password ${MACOS_NOTARIZE_PASS} --team-id <TEAM>`
  3. `xcrun notarytool wait --short <REQUEST-ID>` e `xcrun stapler staple MyApp.dmg`

## Testando instaladores
- Windows: testar em VM Windows — instalar, verificar atalhos no Menu Iniciar, executar, desinstalar e validar entradas do registro/desinstalador.
- macOS: testar em runner/VM macOS — abrir o app, checar comportamento do Gatekeeper e a notarização quando assinada.

## Releases

Para publicar automaticamente, crie uma tag Git (ex.: `git tag v1.0.0 && git push --tags`). O workflow de Actions será executado e a Release conterá os artefatos das plataformas.

## Segurança e observações finais
- Inclua as libs nativas do WeasyPrint no empacotamento ou oriente usuários a instalá-las.
- Teste os executáveis finais nos OS alvo antes de distribuir.

## Arquivos gerados pelo script de empacotamento
- `dist/` — saída do PyInstaller
- `build/` — arquivos intermediários

## Contato / Opções adicionais
É possível adicionar etapas opcionais de assinatura:
- Windows: signtool/osslsigncode
- macOS: codesign + notarização

Posso incluir exemplos de etapas de assinatura no workflow CI, se desejar.

## Instalando os artefatos de release

- Windows: baixe `epub2pdf-installer.exe` na Release do GitHub. Execute como Administrador para instalar em Program Files. O desinstalador e os atalhos no Menu Iniciar são registrados.
- Linux / WSL: baixe `epub2pdf-linux.tar.gz`, extraia e torne o binário executável. Coloque em `/usr/local/bin` ou execute a partir da pasta extraída.

Exemplo de comandos WSL após o download:

```bash
tar -xzf epub2pdf-linux.tar.gz
cd dist
chmod +x epub2pdf
./epub2pdf --version
# opcional: mover para /usr/local/bin
sudo mv epub2pdf /usr/local/bin/
```

Comandos OpenSSL (exemplo local para gerar chave/CSR):

```bash
# gerar chave privada
openssl genrsa -out code_sign_key.pem 2048

# gerar CSR (preencher subject ou usar -subj)
openssl req -new -key code_sign_key.pem -out code_sign.csr -subj "/CN=Ed Amareama/O=Experimental/C=BR"
```