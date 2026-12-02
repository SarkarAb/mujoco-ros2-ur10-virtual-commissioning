# 8. Public release checklist: intellectual property, evidence and claims

## Confidentiality and permission (mandatory review)

The thesis declaration says **industrial process data are anonymised**. Its code availability statement says **the implementation was retained privately**, and public release was not part of the thesis. Verify university and industrial partner rights before making the original code, screenshots, CAD, ROS bags, raw logs or full thesis public.

Checklist:

- [ ] I own or have approval to publish each included source file.
- [ ] No customer names, identifying industrial plant geometry, supplier details or proprietary process information remain.
- [ ] No credentials, SSH keys, network secrets, personal identifiers or passwords are committed.
- [ ] Screenshots and videos are cleared for publication and do not show restricted equipment/configuration.
- [ ] Third-party robot models and tools are referenced via official links rather than copied without permission.
- [ ] Demo values explicitly say **synthetic** where they are not actual thesis geometry.
- [ ] Raw logs are real, kept unmodified except disclosed redaction, and attributed to their original environment.
- [ ] If original scripts are absent, I don't claim that this companion can reproduce the controller run.

## Scientific integrity

- [ ] Document UR10 **CB3** and URSim **3.15.8** rather than assuming UR10e.
- [ ] Distinguish the 129 Cartesian segments from the two joint-space home segments.
- [ ] State 897 **joint trajectory points**, not 897 separate fastening targets.
- [ ] Keep ROS-side, controller-scaled and full MuJoCo-process times separate.
- [ ] Never call a controller error code 0 a proof of physical torque, collision safety or physical commissioning.
- [ ] State that just **one** final successful simulated-controller run was reported.
- [ ] If an updated code version produces different numbers, distinguish the new run clearly rather than mixing it with the original thesis.

## Recommended portfolio media

Your own 60-90-second montage could show:

1. A title slide with task context, anonymised.
2. MuJoCo 6×3 screw pattern and two buckets (if image use is approved).
3. Diagram of world-to-base / TCP compensation.
4. MoveIt 2 operational path and joint-space home transitions.
5. URSim controller GUI and *the matching authentic result* (`error_code=0`).
6. An end card stating: `Controller-level virtual commissioning | not tested on physical UR10`.

Label any re-created illustration as **illustration**, not an authentic execution screenshot. For employment applications, evidence and reproducibility matter more than visual polish.

## GitHub profile and CV excerpt

**Project: UR10 Virtual Commissioning | MuJoCo -> ROS 2 / MoveIt 2 -> URSim**

> Developed an end-to-end controller-level virtual commissioning workflow for an 18-position UR10 screw-fastening task. Converted MuJoCo task geometry into UR-base targets with TCP compensation, planned 129 Cartesian operational motions plus two joint-space home transitions, and assembled a single 897-point timed joint trajectory. Final simulated controller execution in URSim completed with error code 0. (No physical robot tests claimed.)

This text is grounded in the uploaded thesis and is suitable for the CV **provided you can show your original project/evidence if asked**.
