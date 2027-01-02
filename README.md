sa-watchman
===========

[![CI](https://github.com/softasap/sa-watchman/actions/workflows/ci.yml/badge.svg)](https://github.com/softasap/sa-watchman/actions/workflows/ci.yml)

Facebook's watchman

Watchman exists to watch files and record when they change. It can also
trigger actions (such as rebuilding assets) when matching files change.

What the role does
------------------

Installs the [watchman](https://github.com/meta/watchman) file-watching
service from the checksummed prebuilt package of the pinned release
(the 2018-era role built 4.9.0 from source with autogen/configure/make;
the current upstream line ships ready-made `.deb`/`.rpm` binaries, so the
source build flow was replaced), then wires a `watchman` systemd service:

- binary + `watchmanctl` at `/usr/local/bin` (same layout as before)
- `watchman.service` unit running `watchman --foreground` with
  per-service socket `/run/watchman/watchman.sock`, state file
  `/var/lib/watchman/watchman-state.json`, log
  `/var/log/watchman/watchman.log` (dirs managed by systemd via
  `RuntimeDirectory`/`StateDirectory`/`LogsDirectory`)
- watch state persists across service restarts via the state file

Example of usage (all parameters are optional)

Simple

```yaml
  roles:
    - {
        role: "sa-watchman"
      }
```

Advanced:

```yaml
  roles:
    - {
        role: "sa-watchman",
        watchman_version: "v2026.12.28.00",
        watchman_binary_version: "20261226.174613.0",
        watchman_deb_sha256: "f124101d8e9e733635777736414499e2644fe778a0d384d5aa6eac32f34e6c83"
      }
```

Variables
---------

| name | default | meaning |
|------|---------|---------|
| `watchman_version` | `2026.12.28.00` | release version to install (tag `v2026.12.28.00`; legacy default was `4.9.0`) |
| `watchman_binary_version` | `20261226.174613.0` | what `watchman --version` reports (build timestamp, not the tag); version drift triggers reinstall |
| `watchman_release_url` | derived | release download base URL |
| `watchman_deb_sha256` | `f12410...6c83` | sha256 pin of the `.deb` asset |
| `watchman_download_dir` | `/tmp` | staging dir for the downloaded package (removed after install) |
| `watchman_service_name` | `watchman` | systemd unit name |
| `watchman_install_prefix` | `/usr/local/bin` | binary prefix |

Dropped legacy knob: `option_install_nodejs` (2026 boilerplate port) —
dead in the legacy role (set only in the legacy `tests/test.yml`, never
read by any task). The role installs the upstream watchman `.deb`; nodejs
is not a role dependency.

Using watchman against the system service
-----------------------------------------

The service socket is root-owned (`/run/watchman/watchman.sock`); point a
client at it with:

```bash
WATCHMAN_SOCK=/run/watchman/watchman.sock watchman watch-project /path/to/dir
```

Everyday per-user use needs no service at all — watchman clients spawn a
user-local instance on demand (`~/var/run/watchman/<user>-state`), exactly
as before; the system service is meant for service-level watches and
survives restarts through its state file.

Supported platforms
-------------------

Current watchman prebuilt binaries are built on ubuntu-24.04 CI runners and
the `.deb` declares `libc6 (>= 2.39)` (the published `.rpm` ships
byte-identical binaries), so **glibc >= 2.39** is required:

- supported: Ubuntu 24.04+ (noble), Debian 13 (trixie)
- **not supported**: EL9/rocky9 (glibc 2.34 — the binary fails with
  `GLIBC_2.36 not found`), Alpine/musl (no glibc loader; no watchman
  package in the aports repos), Ubuntu jammy / Debian bookworm (glibc too
  old)

Building from source would require compiling Meta's `folly`/`fbthrift`
stack (upstream CI reserves 180 minutes on ubuntu-24.04 runners for it),
which is out of scope for this role; the role fails fast with a precise
message when run on an unsupported platform. Version bump history:
legacy `4.9.0` (2018, source build) → `v2026.12.28.00` (prebuilt release).

Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-watchman` role using the command


`
   ansible-galaxy install softasap.sa-watchman
`

the role will be available in the folder `library/softasap.sa-watchman`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-watchman"
       }

```



Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
