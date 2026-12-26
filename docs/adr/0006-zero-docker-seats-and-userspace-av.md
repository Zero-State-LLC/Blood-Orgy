# Zero-Docker Seat Fabric and userspace A/V pipes

Docker is optional, not a runtime requirement. Psycursis Blood mirrors Python's zero-Docker `SeatProviderKind` variants (`BwrapOverlay`, `CloudHypervisor`), pure `caps: []` JSON builders for rootless `bwrap --overlay` and Firecracker / Cloud Hypervisor Unix-socket snapshot/restore payloads, and pure userspace A/V probe descriptors (`WebRtcBrowser`, `PipeWireUserspace`) alongside the honest `HostLoopback` probe.

## Consequences

- Blood guest agents and control planes orchestrate rootless Bubblewrap Seats, KVM microVMs, and browser WebRTC Colleague calls with zero Docker daemon dependency.
- Pure `caps: []` package guarantees remain unchanged.
