# Open-source AI integration scope

Additive candidate register. No dependency installation, upstream import, live connector, data transfer or change to runtime behavior. Preserve existing standalone behavior, permissions, licensing and product ownership. Do not download or execute unreviewed code or weights. Use only explicitly authorized versioned adapters; all candidate versions/licenses/SBOM remain pending. Public distributions require separate review.

| Blueprint | Capability | Candidate upstream |
|---|---|---|
| G4/O4/C4 | Agent execution and status | [Goose](https://github.com/block/goose); [OpenHands](https://github.com/OpenHands/OpenHands) |
| G4/O4 | Isolated code interpreter | [Jupyter kernel](https://github.com/ipython/ipykernel); [gVisor](https://github.com/google/gvisor); [Firecracker](https://github.com/firecracker-microvm/firecracker) |
| C4/O4 | Browser and computer use | [Playwright](https://github.com/microsoft/playwright); OS accessibility APIs |
| C4 | Post-action verification | [OpenCV](https://github.com/opencv/opencv); [OpenTelemetry](https://github.com/open-telemetry/opentelemetry-python) |
| C5 | Agent evaluation | [Promptfoo](https://github.com/promptfoo/promptfoo) |

G = Gemini; O = OpenAI; C = Claude. Each row is a target capability, not proof of implementation. Use synthetic fixtures, verify existing tests, isolate optional feature integration and document rollback. No automatic paid fallback.
