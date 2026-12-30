# Steven-N Homebrew tap

## c2blood

The formula will appear here after the first public stable release passes installation tests.

```sh
brew install Steven-N/tap/c2blood
c2blood doctor
```

The binaries support Apple silicon macOS and Linux on x86_64 and arm64.
Install Blood 0.0.28 and Clang separately for translation.

## Publishing

[Update c2blood](https://github.com/Steven-N/homebrew-tap/actions/workflows/update.yml)
checks the latest public GitHub release of Steven-N/c2blood hourly. Use **Run workflow**
on main to check immediately. GitHub can disable scheduled runs after 60 days of
repository inactivity. If disabled, click **Enable workflow** before running it.

Publish a stable tag like `v1.2.3` as the latest release with `SHA256SUMS` and
all three platform archives. The workflow verifies each archive, renders the
formula from `scripts/c2blood.rb.in`, and runs Homebrew installation and tests
on all three platforms before committing to main. Only the publishing job has
write access. No cross-repository credentials are needed.

Versions are immutable. Publish a higher version to replace a release.
Update the Blood requirement in the template and this README when it changes.
Run `python3 -B -m unittest discover -s scripts` locally to test the generator.
