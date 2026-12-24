{
  description = "AnTT Reader, an offline bilingual specification-reading course";
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";
  outputs = { self, nixpkgs }: let
    system = "x86_64-linux";
    pkgs = import nixpkgs {
      inherit system;
      config.allowUnfree = true;
      config.android_sdk.accept_license = true;
    };
    sdk = (pkgs.androidenv.composeAndroidPackages {
      platformVersions = [ "36" ];
      buildToolsVersions = [ "35.0.0" ];
      includeNDK = false;
    }).androidsdk;
    aapt = pkgs.stdenv.mkDerivation {
      pname = "reader-aapt2";
      version = "8.13.2-14304508";
      src = pkgs.fetchurl {
        url = "https://dl.google.com/android/maven2/com/android/tools/build/aapt2/8.13.2-14304508/aapt2-8.13.2-14304508-linux.jar";
        hash = "sha256-g5YJ1td21t1goCqld9lxk84+ZQzx3qq/BiMh4ju9a/Y=";
      };
      nativeBuildInputs = [ pkgs.unzip pkgs.autoPatchelfHook ];
      buildInputs = [ pkgs.stdenv.cc.cc.lib ];
      unpackPhase = "unzip -q $src aapt2";
      installPhase = "install -Dm755 aapt2 $out/bin/aapt2";
    };
  in {
    packages.${system}.default = pkgs.stdenvNoCC.mkDerivation {
      pname = "antt-reader";
      version = "0.3.1";
      src = builtins.path {
        path = ./.;
        name = "antt-reader-source";
        filter = path: type: let name = baseNameOf path; in
          !(builtins.elem name [ "dist" "validation" "node_modules" "__pycache__" ".git" ".direnv" "keys" "signing" ".secrets" "signing.properties" ])
          && builtins.match "(result(-.*)?|.*\\.(jks|keystore|p12|pfx|pk8|pem|key)|\\.env(\\..*)?)" name == null;
      };
      nativeBuildInputs = [ pkgs.python3 pkgs.jdk17 ];
      buildPhase = ''
        mkdir -p dist
        python3 tools/build-apk.py --unsigned --sdk ${sdk}/libexec/android-sdk --jdk ${pkgs.jdk17} --aapt2 ${aapt}/bin/aapt2
      '';
      installPhase = ''
        mkdir -p $out
        cp dist/antt-reader-0.3.1-unsigned.apk $out/
      '';
      dontFixup = true;
    };
  };
}
