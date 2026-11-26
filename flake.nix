{
  description = "EXEUbot dev shell";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.11";
    flake-utils.url = "github:numtide/flake-utils";
  };

  outputs = { self, nixpkgs, flake-utils }:
    flake-utils.lib.eachDefaultSystem (system:
      let
        pkgs = import nixpkgs { inherit system; };
        python = pkgs.python311;
      in {
        devShells.default = pkgs.mkShell {
          packages = with pkgs; [
            python
            poetry
            ffmpeg
            git
            libffi
            openssl
            zlib
            pkg-config
          ];

          shellHook = ''
            export POETRY_VIRTUALENVS_IN_PROJECT=true

            echo "=== EXEUbot Development Flake Shell ==="
            echo "Python: $(python3 --version)"
            echo "Poetry: $(poetry --version)"
            echo "FFmpeg: $(ffmpeg -version | head -n 1 2>/dev/null || true)"
          '';
        };
      }
    );
}
