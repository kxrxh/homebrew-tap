cask "mnevo" do
  version "0.3.1"
  sha256 "ab81c23c9fb20f9b9a9de9e90e124385d2a72a8711e7c014a9f865fd865902df"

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
