# Repository workflow diagram

```mermaid
flowchart TD
  A[Developer] --> B[feature branch]
  B --> C[Pull request to develop]
  C --> D[CI: CSV validation and unit tests]
  D -->|Pass + review| E[Merge to develop]
  D -->|Fail| B
  E --> F[Release preparation]
  F --> G[Pull request to protected main]
  G --> H[Required checks and approval]
  H -->|Approved| I[Merge and tag release]
  H -->|Rejected| F
```

`main` is the protected release branch. Configure protection in the
Git hosting service; a YAML workflow alone does not enforce branch protection.
