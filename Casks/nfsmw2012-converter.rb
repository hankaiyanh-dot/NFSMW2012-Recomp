cask "nfsmw2012-converter" do
  version "0.1.0-alpha-r3"
  sha256 "362b2f48021ed71923af8fda7afcee86d2c35e914854201333571b8346f6a68b"

  url "https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/releases/download/v#{version}/NFSMW2012-Converter-v0.1.0-alpha-R3.zip"
  name "NFSMW2012 Converter"
  desc "Native ARM64 converter for a compatible Xbox 360 game image"
  homepage "https://github.com/hankaiyanh-dot/NFSMW2012-Recomp"

  depends_on arch: :arm64
  depends_on macos: ">= :sequoia"

  app "NFSMW2012 Converter.app"

  caveats <<~EOS
    This is the standalone converter, not the game.
    Requires a compatible original ISO, lawfully obtained matching Metal driver,
    official ReXGlue SDK 0.14.0, Apple Command Line Tools, CMake and Ninja.
    The Metal driver is not included. The app is ad-hoc signed, not notarized.
    See https://github.com/hankaiyanh-dot/NFSMW2012-Recomp/tree/main/converter
  EOS
end
