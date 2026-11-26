{ pkgs ? import <nixpkgs> {} }:

let
  python = pkgs.python311;
in
pkgs.mkShell {
  name = "exeubot-dev-shell";

  packages = with pkgs; [
    python
    poetry
    ffmpeg
    git
    # Native dependencies for C-extensions like cryptg
    libffi
    openssl
    zlib
    pkg-config
    stdenv.cc
  ];

  shellHook = ''
    export POETRY_VIRTUALENVS_IN_PROJECT=true
    export LD_LIBRARY_PATH="${pkgs.lib.makeLibraryPath [ pkgs.zlib pkgs.openssl pkgs.libffi ]}:$LD_LIBRARY_PATH"

    echo "=== EXEUbot Development Shell ==="
    echo "Python: $(python3 --version)"
    echo "Poetry: $(poetry --version)"
    echo "FFmpeg: $(ffmpeg -version | head -n 1)"
    echo "Run 'poetry install' to sync dependencies."
  '';
}
