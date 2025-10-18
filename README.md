# epub2pdf — Conversor EPUB ↔ PDF (vibe-coded)

Bem-vindo! Este projeto é um conversor leve EPUB ↔ PDF com interface gráfica (PySide6) e ferramentas para empacotamento. É um projeto "vibe-coded": simples, prático e pensado para aprendizado, forks rápidos e colaboração.

## O que ele faz

- Converte EPUB para PDF (usa WeasyPrint para renderizar HTML extraído do EPUB).
- Converte PDF para EPUB (extrai conteúdo do PDF e embala em EPUB simples).
- Oferece uma GUI (PySide6) e scripts para empacotamento com PyInstaller.

## Por que este projeto existe

- Mostrar um fluxo simples de conversão EPUB↔PDF.
- Demonstrar empacotamento de apps Python com GUI e CI multiplataforma.

## Comece rápido (desenvolvimento local)

1. Clone o repositório:

```bash
git clone <repo-url>
cd epub2pdf
```

2. Crie e ative o venv recomendado:

```bash
python3 -m venv .epub2pdf
source .epub2pdf/bin/activate
pip install -r requirements.txt
```

3. Rode a GUI (modo desenvolvimento):

```bash
python gui.py
```

4. Rode os testes:

```bash
# execute com o repositório no PYTHONPATH
PYTHONPATH=. pytest -q
```

## Como empacotar (local, Linux)

Use o wrapper `build.sh` para gerar um executável Linux com PyInstaller:

```bash
source .epub2pdf/bin/activate
./build.sh --target linux --format onefile
# saída: dist/epub2pdf
```

## Observações sobre builds multiplataforma

- Não é possível gerar executáveis nativos de Windows/macOS diretamente no Linux com PyInstaller. Use o workflow do GitHub Actions para builds em cada sistema operacional.
- O workflow principal é `.github/workflows/release.yml`.

## Assinatura de código (resumo)

- Para releases públicas e confiáveis, adquira um certificado de assinatura de código (Windows: PFX; macOS: Apple Developer).
- Segredos de CI esperados (quando for assinar):

  - `WINDOWS_SIGN_CERT` (PFX em base64)
  - `WINDOWS_SIGN_PASS`
  - `MACOS_SIGN_IDENTITY`, `MACOS_NOTARIZE_USER`, `MACOS_NOTARIZE_PASS`

- Para testes do pipeline, existe suporte a um PFX autoassinado (`ci_test.pfx`) — serve apenas para validar o processo.

## Segurança — NÃO comite chaves privadas

- `.gitignore` já exclui: `*.pfx`, `*.pem`, `*.csr`, `dist/`, `build/`, `.epub2pdf/`.
- Mantenha chaves locais fora do repositório e utilize secrets do GitHub para CI.

## Como contribuir (curto e direto)

1. Fork → clone → crie um branch:

```bash
git checkout -b feat/minha-mudanca
```

2. Faça commits pequenos e claros
3. Rode os testes: `PYTHONPATH=. pytest -q`
4. Abra um Pull Request descrevendo a mudança e testes realizados

## Dicas para colaboradores

- Para testar builds Windows, use o workflow manual `self-sign-test.yml` ou rode o CI via dispatch.
- Não comite binários grandes; use artefatos do Actions para distribuição.

## Arquivos úteis

- `engine.py` — implementação das conversões
- `gui.py` — interface PySide6
- `scripts/` — scripts de empacotamento e helpers
- `.github/workflows/` — CI e release
- `build.sh`, `epub2pdf.spec` — helpers locais para PyInstaller

## Problemas e ideias

- Abra uma Issue (marque como `bug` ou `enhancement`) ou envie um PR.

Obrigado por olhar o projeto! Se quiser, eu posso adicionar um template de PR e um guia de contribuição mais detalhado.
# epub2pdf — Conversor EPUB ↔ PDF (vibe-coded)

Bem-vindo! Este projeto é um conversor leve EPUB ↔ PDF com interface gráfica (PySide6) e algumas ferramentas para empacotamento. É "vibe-coded": direto ao ponto, ótimo para aprendizado, forks rápidos e contribuição.

O que ele faz

- Converte EPUB para PDF (usa WeasyPrint para renderizar HTML extraído do EPUB).
- Converte PDF para EPUB (extrai conteúdo do PDF e embala em EPUB simples).
- Oferece uma GUI (PySide6) e scripts para empacotamento com PyInstaller.

Por que este projeto existe

- Mostrar um fluxo simples de conversão EPUB↔PDF.
- Demonstrar empacotamento de apps Python com GUI e CI multiplataforma.

Comece rápido (desenvolvimento local)

1) Clone o repositório

```bash
git clone <repo-url>
cd epub2pdf
```

2) Crie e ative o venv recomendado

```bash
python3 -m venv .epub2pdf
source .epub2pdf/bin/activate
pip install -r requirements.txt
```

3) Rode a GUI (modo desenvolvimento)

```bash
python gui.py
```

4) Rode os testes

```bash
# execute com o repositório no PYTHONPATH
PYTHONPATH=. pytest -q
```

Como empacotar (local, Linux)

Use o wrapper `build.sh` para gerar um único executável Linux com PyInstaller:

```bash
source .epub2pdf/bin/activate
./build.sh --target linux --format onefile
# saída: dist/epub2pdf
```

Observações sobre builds multiplataforma

- Não é possível gerar executáveis nativos de Windows/macOS diretamente no Linux com PyInstaller. Use o workflow do GitHub Actions para builds em cada sistema operacional.
- O workflow principal é `.github/workflows/release.yml`.

Assinatura de código (resumo)

- Para releases públicas e confiáveis, compre um certificado de assinatura de código (Windows: PFX; macOS: Apple Developer).
- Segredos usados em CI (quando disponível):
  - `WINDOWS_SIGN_CERT` (PFX em base64)
  - `WINDOWS_SIGN_PASS`
  - `MACOS_SIGN_IDENTITY`, `MACOS_NOTARIZE_USER`, `MACOS_NOTARIZE_PASS`
- Para testes do pipeline, há suporte para um PFX autoassinado (`ci_test.pfx`) — útil apenas para validar processos (isso NÃO é confiável para distribuição pública).

Segurança — NÃO comite chaves privadas

- `.gitignore` já exclui: `*.pfx`, `*.pem`, `*.csr`, `dist/`, `build/`, `.epub2pdf/`.
- Se você gerou chaves localmente, mantenha-as fora do repositório e use segredos do GitHub para CI.

Como contribuir (curto e direto)

1. Fork → clone → crie um branch: `git checkout -b feat/minha-mudanca`
2. Faça commits pequenos e claros
3. Rode os testes localmente: `PYTHONPATH=. pytest -q`
4. Abra um Pull Request explicando a mudança e como testar

Dicas para colaboradores

- Para testar builds Windows, use o workflow manual `self-sign-test.yml` ou rode o CI via dispatch.
- Não comite binários grandes; use artefatos do Actions para distribuição.

Arquivos úteis

- `engine.py` — implementação das conversões
- `gui.py` — interface PySide6
- `scripts/` — scripts de empacotamento e helpers
- `.github/workflows/` — CI e release
- `build.sh`, `epub2pdf.spec` — helpers locais para PyInstaller

Problemas e ideias

- Abra uma Issue (marque como `bug` ou `enhancement`) ou envie um PR direto.

Obrigado por dar uma olhada! Se quiser, eu posso adicionar um template de PR e um guia de contribuição mais detalhado.
# epub2pdf — Conversor EPUB ↔ PDF (vibe-coded)

Bem-vindo! Este projeto é um pequeno conversor EPUB ↔ PDF com interface gráfica (PySide6) e uma CLI mínima. É um projeto "vibe coded": leve, prático e feito para aprendizado e experimentação — perfeito para forks, contribuições rápidas e testes locais.

O que ele faz
- Converte EPUB para PDF (usa WeasyPrint para renderizar HTML extraído do EPUB).
- Converte PDF para EPUB (extraindo conteúdo do PDF e embalando em EPUB simples).
- Fornece uma interface gráfica com PySide6 e uma peça de código para empacotar para distribuição com PyInstaller.

Por que este projeto existe
- Aprender a empacotar apps Python com GUI.
- Ter um exemplo prático de manipulação de EPUB/PDF com bibliotecas modernas.
- Demonstrar um fluxo mínimo de CI para builds multiplataforma e (opcional) assinatura de artefatos.

Rápido: como usar (desenvolvimento local)

1) Clone e entre na pasta

```bash
git clone <repo-url>
cd epub2pdf
```

2) Use o venv recomendado (opcional mas recomendado)

```bash
python3 -m venv .epub2pdf
source .epub2pdf/bin/activate
pip install -r requirements.txt
```

3) Rode a GUI (modo dev)

```bash
python gui.py
```

4) Testes

```bash
# execute com o repo na PYTHONPATH
PYTHONPATH=. pytest -q
```

Como empacotar (local, Linux)

Para builds multiplataforma use o workflow do GitHub Actions (recomendado). Localmente você pode gerar um binário Linux:

```bash
source .epub2pdf/bin/activate
./build.sh --target linux --format onefile
# saída em: dist/epub2pdf
```

Sobre builds para Windows/macOS
- Não é possível gerar executáveis nativos de Windows/macOS diretamente no Linux com PyInstaller. Use o CI (GitHub Actions) que gera artefatos em cada runner.

CI e releases
- O workflow `.github/workflows/release.yml` cria builds para Ubuntu/Windows/macOS e faz upload dos artefatos.
- Há um workflow manual `self-sign-test.yml` para testar assinatura com um PFX de teste (útil para validação do pipeline).

Assinatura de código e chaves (resumo rápido)
- Para releases reais você deve comprar um certificado de assinatura de código (Windows: PFX; macOS: Apple Developer). Os segredos esperados (quando for assinar) são:
  - `WINDOWS_SIGN_CERT` (PFX em base64)
  - `WINDOWS_SIGN_PASS`
  - `MACOS_SIGN_IDENTITY`, `MACOS_NOTARIZE_USER`, `MACOS_NOTARIZE_PASS` (para notarização)
- Para testes locais usamos um PFX autoassinado (`ci_test.pfx`) — ele serve só para validar o pipeline; Windows mostrará aviso de segurança ao usuário final.

Segurança — NÃO comitar chaves privadas
- O arquivo `.gitignore` já protege `*.pfx`, `*.pem`, `*.csr` e a pasta `.epub2pdf`.
- Se você tiver chaves/arquivos sensíveis no diretório, mova-os para um local seguro fora do repositório e não os comite.

Como contribuir (curto e direto)
1. Fork e clone
2. Abra um branch: `git checkout -b feat/minha-mudanca`
3. Faça commits pequenos e claros
4. Rode os testes: `PYTHONPATH=. pytest -q`
5. Crie um Pull Request descrevendo o objetivo e teste(s) realizados

Dicas para colaboradores
- Se for mexer na parte de empacotamento, rode localmente o `./build.sh` para reproduzir a build Linux. Para validar Windows, use o workflow manual `self-sign-test.yml` ou crie uma branch e rode o `release.yml` por dispatch.
- Evite commitar grandes binários. Use artefatos do Actions para distribuir executáveis.

Arquivos úteis no repositório
- `engine.py` — lógica de conversão EPUB↔PDF
- `gui.py` — PySide6 GUI
- `scripts/` — scripts de empacotamento, assinatura e helpers
- `.github/workflows/` — workflows de build/release
- `build.sh` e `epub2pdf.spec` — helpers locais para PyInstaller

Problemas ou ideias
- Abra uma Issue com o rótulo `enhancement` para features ou `bug` para correções. Se preferir, abra um PR diretamente.

Obrigado por olhar o projeto — é simples, prático e feito com a vibe de aprender e compartilhar. Se quiser, posso ajudar a configurar um template de PR ou adicionar um guia mais detalhado de desenvolvimento.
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