cask "mnevo" do
  version "0.3.4"
  sha256 "00a776941543984067f27f6583820eba2e701ec859e80ad008c6ab7ff104fde5"

  url "https://github.com/kxrxh/mnevo/releases/download/v#{version}/Mnevo-#{version}-arm64-local.dmg"
  name "Mnevo"
  desc "Clipboard history manager"
  homepage "https://github.com/kxrxh/mnevo"

  livecheck do
    url :url
    strategy :github_latest
  end

  depends_on arch: :arm64
  depends_on macos: :ventura

  app "Mnevo.app"

  caveats <<~EOS
    Mnevo is ad-hoc signed and not notarized. On first launch, macOS may
    require approval in System Settings > Privacy & Security.
  EOS
end
