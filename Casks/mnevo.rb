cask "mnevo" do
  version "0.3.2"
  sha256 "54f756d7558dc3f1e56ca10b9db10d505ee537fded75aca65309408a6ba6a2f6"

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
