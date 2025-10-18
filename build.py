#!/usr/bin/env python3
"""Simple build CLI for packaging the app.

Usage: python build.py --target linux --format onefile
"""
import argparse
import subprocess
import sys
import os

HERE = os.path.dirname(__file__)
PYINSTALLER = sys.executable + ' -m PyInstaller'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--target', choices=['linux','windows','macos'], default='linux')
    p.add_argument('--format', choices=['onefile','onedir'], default='onefile')
    args = p.parse_args()

    if args.target != 'linux':
        print('Cross-building is not supported locally. Use CI for cross-platform builds.')
        sys.exit(1)

    mode = '--onefile' if args.format == 'onefile' else '--onedir'
    cmd = f"{sys.executable} -m PyInstaller {mode} --name epub2pdf --add-data 'assets:assets' pyinstaller.spec"
    print('Running:', cmd)
    subprocess.check_call(cmd, shell=True)

if __name__ == '__main__':
    main()
