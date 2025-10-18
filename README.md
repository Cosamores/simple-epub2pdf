EPUB↔PDF Converter — Packaging guide

This project contains a small EPUB↔PDF converter with a PySide6 GUI. This README documents building and packaging for Linux locally and creating cross-platform packages using GitHub Actions.

Requirements
- Python 3.10+ (project venv `.epub2pdf` used in development)
- System dependencies for WeasyPrint (Linux example below)

WeasyPrint native dependencies (Linux Debian/Ubuntu):

```bash
sudo apt-get install -y libpango-1.0-0 libpangocairo-1.0-0 libcairo2 libgdk-pixbuf2.0-0 libffi-dev libxml2 libxslt1.1
```

Local packaging (Linux)

1. Activate the venv (if you use the provided `.epub2pdf` venv):

```bash
source .epub2pdf/bin/activate
```

2. Install build requirements (PyInstaller):

```bash
pip install pyinstaller
```

3. Build a single-file executable for Linux:

```bash
./build.sh --target linux --format onefile
```

Cross-platform builds

You cannot produce Windows or macOS native executables from a Linux machine with PyInstaller. To build cross-platform artifacts we provide a GitHub Actions workflow that builds on runners for each OS. Trigger it by pushing a tag or running the `release.yml` workflow manually.

CI workflow

- `.github/workflows/release.yml` builds Linux/macOS/Windows artifacts using GitHub-hosted runners and uploads the artifacts to the Actions run.

Packaging options

- `--format onefile` produces a single-file executable (PyInstaller `--onefile`).
- `--format onedir` produces a folder with dependencies.

Platform-specific packaging notes

- Windows (NSIS): the workflow builds a single-file executable and then creates a simple NSIS installer. The workflow installs `nsis` on the runner and uses `makensis` to build an installer. For production builds you should extend the NSIS script with icons, shortcuts, registry entries, and code signing.

- macOS (DMG): the workflow produces a simple compressed DMG containing the `epub2pdf` executable. For macOS GUI apps you may prefer to wrap the app in a proper `.app` bundle and sign/notarize it. Notarization requires an Apple Developer account and certificates.

WeasyPrint native dependencies reminder

WeasyPrint relies on system libraries (cairo, pango, gdk-pixbuf, libffi, libxml2, libxslt). On macOS and Windows these are typically included with WeasyPrint wheels, but on Linux you must ensure target systems have the required packages installed. Example (Debian/Ubuntu):

```bash
sudo apt-get install -y libcairo2 libpango-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libffi-dev libxml2 libxslt1.1
```

If you need fully self-contained binaries that include these dependencies, consider building in a Docker image and packaging the C libraries alongside your executable, or use platform-specific packaging channels (MSI/NSIS for Windows with bundled DLLs, PKG for macOS bundling dylibs).

Installer best-practices and signing

Windows (NSIS)
- Use the NSIS template at `scripts/windows/installer.nsi` (basic). It creates Start Menu shortcuts and registers an uninstaller.
- Add an `.ico` file to `assets/` and copy it into the installer package to show an icon in Start Menu shortcuts.
- Code-sign the installer for end-user trust. In CI add secrets for a code signing certificate (PFX) and password. Example flow:
	1. Add secrets: `WINDOWS_SIGN_CERT` (base64-encoded .pfx), `WINDOWS_SIGN_PASS`.
	2. In the Windows job: decode the cert, install `osslsigncode` or use `signtool` with a Microsoft CA, and sign the built `.exe` and the installer `.exe`.

macOS (.app + DMG)
- Create a proper `.app` bundle (script included at `scripts/macos/build_dmg.sh`). Put an `icon.icns` in `assets/` to brand the app.
- Sign and notarize the `.app` with Apple Developer credentials. In CI add secrets: `MACOS_SIGN_IDENTITY`, `MACOS_NOTARIZE_USER`, `MACOS_NOTARIZE_PASS`, and optionally an API key. The notarization steps typically look like:
	1. `codesign --options runtime --sign "${MACOS_SIGN_IDENTITY}" MyApp.app`
	2. `xcrun notarytool submit MyApp.dmg --apple-id ${MACOS_NOTARIZE_USER} --password ${MACOS_NOTARIZE_PASS} --team-id <TEAM>`
	3. `xcrun notarytool wait --short <REQUEST-ID>` and staple: `xcrun stapler staple MyApp.dmg`

Testing installers
- Test the Windows NSIS installer in a Windows VM: install, verify Start Menu shortcuts, launch executable, uninstall, and ensure registry/uninstaller entries are cleaned.
- Test macOS `.app` in a macOS runner/VM: open, check Gatekeeper behavior (unsigned), and verify notarization status when signed.


Releases

To publish installables automatically, create a Git tag in the repo (for example `git tag v1.0.0 && git push --tags`). The GitHub Actions workflow will run on the tag push and create a Release containing the artifacts produced on each platform.

Security and notes

- WeasyPrint requires native libs; include these in your packaging or instruct users to install them.
- Test the final executables on target OS before releasing.

Files created by packaging script:
- `dist/` - PyInstaller output
- `build/` - intermediate files

Contact

If you want, I can add code signing steps for Windows (signtool) and macOS (codesign) as optional stages in the CI workflow.

Installing release artifacts

- Windows: download `epub2pdf-installer.exe` from the GitHub release. Run the installer as Administrator to install to Program Files. An uninstaller is registered and Start Menu shortcuts are created.
- Linux / WSL: download the `epub2pdf-linux.tar.gz`, extract and give the `epub2pdf` binary executable permission. You can place it in `/usr/local/bin` or run it from the extracted folder.

Example WSL commands after download:

```bash
tar -xzf epub2pdf-linux.tar.gz
cd dist
chmod +x epub2pdf
./epub2pdf --version
# optionally move it to /usr/local/bin
sudo mv epub2pdf /usr/local/bin/
```



# generate a private key
openssl genrsa -out code_sign_key.pem 2048

# generate CSR (fill in subject details or use -subj)
openssl req -new -key code_sign_key.pem -out code_sign.csr -subj "/CN=Ed Amareama/O=Experimental/C=BR"