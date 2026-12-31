class C2blood < Formula
  desc "Compile C libraries into pure Blood packages with no FFI"
  homepage "https://github.com/Steven-N/c2blood"
  version "0.1.0"
  license "MIT"

  on_macos do
    on_arm do
      url "https://github.com/Steven-N/c2blood/releases/download/v#{version}/c2blood-#{version}-macos-arm64.tar.gz"
      sha256 "b4f673698aa05fb89a12276b23677de16778f4299cbc14e89cd0506282fee33e"
    end
  end

  on_linux do
    on_arm do
      url "https://github.com/Steven-N/c2blood/releases/download/v#{version}/c2blood-#{version}-linux-arm64.tar.gz"
      sha256 "b99573c13b4b3b0b85fc49fc2c19684c6dc237d5ad2a129769981409e9cc6be9"
    end

    on_intel do
      url "https://github.com/Steven-N/c2blood/releases/download/v#{version}/c2blood-#{version}-linux-x86_64.tar.gz"
      sha256 "23d3d5a894fdaa896f13a0d0fc8823ae59d52477cdde49637cd4bf24fdb2f224"
    end
  end

  def install
    bin.install "c2blood", "c2blood-cc", "c2blood-ar"
  end

  def caveats
    <<~EOS
      c2blood requires Blood 0.0.28 and Clang at runtime:
        - Blood 0.0.28: https://github.com/anomalyco/blood/releases/tag/v0.0.28
        - Clang: Xcode Command Line Tools on macOS (`xcode-select --install`),
          or `clang` from your system package manager on Linux.

      Run `c2blood doctor` to verify your toolchain setup.
    EOS
  end

  test do
    require "json"
    assert_equal version.to_s, shell_output("#{bin}/c2blood --version").strip
    assert_predicate bin/"c2blood-cc", :executable?
    assert_predicate bin/"c2blood-ar", :executable?

    # `c2blood doctor --json` exits 1 when Blood is absent in Homebrew's clean
    # test sandbox, while still emitting a complete JSON diagnostic report.
    output = Utils.popen_read(bin/"c2blood", "doctor", "--json")
    report = JSON.parse(output)
    assert_equal version.to_s, report["version"]
    assert_equal "standalone", report["mode"]
    assert_equal "embedded", report.dig("assets", "status")
  end
end
