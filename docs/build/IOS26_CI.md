# iOS 26 XNU public CI build (license-safe)

This branch builds XNU `xnu-12377.121.6` on a macOS GitHub runner from public sources only.
No IPSW, DMG, KDK, kext, firmware or Apple private header is committed to this repository.

- Workflow: `.github/workflows/ios26-macos.yml`
- Guard: `tools/tests/check-no-closed-assets.py` (runs before every build)
- Build inputs fetched at run time: Apple OSS XNU tags, AvailabilityVersions, libdispatch,
  and the public RavynOS firehose kernel header.
- KDK is installed on the runner as a build input only and is never uploaded.

## Current status

The pipeline compiles most of XNU, but still stops in Apple private build inputs:

1. `os/firehose_buffer_private.h` is absent from the public 12377 tag; a public kernel copy is
   used for the header.
2. `libfirehose_kernel.a` is not built by the public XNU make; the UniXNU recipe builds it from
   public libdispatch, but it still needs private XNU/KDK headers such as
   `machine/cpu_number.h` and the atomic helper headers.
3. Linking the kernel additionally needs Apple KernelSupport libraries shipped only in an
   Xcode/KDK environment.

No bypass is committed: the workflow fails rather than fabricating an artifact.

## Running

```
gh workflow run ios26-macos.yml
gh run watch
```
