# Tail-integration obligations

Status: FROZEN BEFORE K2 DERIVATION

Freeze time: 2026-08-24T15:48:42.3274047+08:00

K2 must convert pointwise fixed-z bounds to expectation bounds term by term. For every monomial in w_z=sqrt(z/n), including coefficients involving a,b,d,r and ell, the record must give its integration domain, expectation scale, and final absorption target.

The integration must separately cover z below the first certified level, z in the certified interval, z above the interval through deterministic clipping, and the small-n case in which the nominal interval may be empty. The event E_z is not required to be nested, but no random z may be substituted into a pointwise statement.

Layer-cake or an equivalent exact identity must be written. Statements such as integrate the tail are insufficient. Any coefficient whose expectation contribution cannot be absorbed by the frozen O target q+a y+x^2 or R target q+b x+y^2 triggers a failure terminal.
