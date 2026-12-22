# RIG_SPEC — shared voxel humanoid rig

## Objective
Build one reusable humanoid skeleton for court officials, palace attendants, family members and most soldier archetypes. Create a separate rig extension for riders/horse interaction or complex props only when necessary.

## Required bones
`root`, `pelvis`, `spine`, `chest`, `neck`, `head`, `clavicle.L`, `upper_arm.L`, `forearm.L`, `hand.L`, mirrored right-side bones, `thigh.L`, `shin.L`, `foot.L`, `toe.L` and mirrored right-side bones. Optional accessory sockets: `socket_hand.L/R`, `socket_back`, `socket_head`, `socket_waist`.

## Deformation policy
Voxel geometry should rotate as rigid blocks at joints rather than deform like realistic skin. Prefer separate rigid mesh parts parented/weighted to bones. Use simple hinge motion with controlled overlap at shoulders, elbows, hips and knees.

## Actions
Create named Actions with a consistent naming pattern: `ACT_<CHARACTER_ID>_<ACTION>`. Keep idle/walk/turn/bow/salute/reading/writing/guard/patrol and role-specific actions separated. Record frame ranges and looping behavior in metadata.

## Test matrix
Test neutral pose, T-pose, arms forward, salute, bow, sit/stand if needed, walk cycle, and role props attached to sockets. Check that sleeves, robes, hats, badges and hand-held objects do not intersect in unacceptable ways.
