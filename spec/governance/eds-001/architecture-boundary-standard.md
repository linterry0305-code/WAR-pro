# EDS-001 Architecture Boundary Standard

## Allowed without new ADR

- Add a component entirely inside an authorized module boundary.
- Consume an approved public contract without changing it.
- Add tests, documentation, and traceability for authorized behavior.
- Make additive implementation changes explicitly listed in an authorized ET.

## Prohibited without approved ADR and new authorization

- Change layer dependency or create a new cross-layer dependency.
- Modify an approved contract semantic, public interface, or architecture responsibility.
- Merge Evidence and Knowledge responsibilities or make either an implicit dependency of the other.
- Introduce persistence, external integration, or a new execution mode outside ET scope.
- Add a parallel rule system to validation, compatibility, classification, or reporting.

## Checklist

- Does the change stay in its stated module?
- Are allowed and forbidden dependencies unchanged?
- Does the change impact no more than the declared interfaces?
- Is an ADR required by the existing governance rules?

## Traceability

EDS-ARCH-001.
