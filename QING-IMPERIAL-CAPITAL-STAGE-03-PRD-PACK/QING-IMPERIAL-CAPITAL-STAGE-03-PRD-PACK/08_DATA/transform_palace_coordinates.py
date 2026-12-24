#!/usr/bin/env python3
"""Transform Forbidden City palace-local coordinates into city-local and world coordinates.

The four gate names are not enough to derive all gate coordinates. The east/west
side gates are intentionally left unresolved because published research discusses
their southward displacement from the wall midline. Supply mapped u/v for them only
after a historic plan overlay.
"""
import argparse, json, math

def round_half_away_from_zero(value: float) -> int:
    return math.floor(value + 0.5) if value >= 0 else math.ceil(value - 0.5)

def transform(u: float, v: float, snap: bool = False) -> dict:
    theta = math.radians(2.5)
    du, dv = u - 600.0, v - 775.0
    x_local = 2600.0 + du * math.cos(theta) + dv * math.sin(theta)
    z_local = 3275.0 - du * math.sin(theta) + dv * math.cos(theta)
    world_x = 21500.0 + x_local
    world_z = -5000.0 + z_local
    result = {
        "palace_local": {"u": u, "v": v},
        "city_local_unrounded": {"x": x_local, "z": z_local},
        "world_unrounded": {"x": world_x, "z": world_z},
        "orientation_degrees_west_of_north": 2.5,
    }
    if snap:
        result["city_local_block"] = {"x": round_half_away_from_zero(x_local), "z": round_half_away_from_zero(z_local)}
        result["world_block"] = {"x": round_half_away_from_zero(world_x), "z": round_half_away_from_zero(world_z)}
        result["rounding"] = "nearest integer, half away from zero"
    return result

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--u", type=float, help="palace local east coordinate")
    ap.add_argument("--v", type=float, help="palace local south coordinate")
    ap.add_argument("--gates", action="store_true", help="emit axial gate anchors and unresolved side-gate slots")
    ap.add_argument("--snap", action="store_true", help="include deterministic integer block anchors")
    args = ap.parse_args()
    if args.gates:
        out = {
            "Wumen_south": transform(600, 1550, snap=args.snap),
            "Shenwumen_north": transform(600, 0, snap=args.snap),
            "Donghuamen_east": {"status":"MAP_OVERLAY_REQUIRED","wall_side":"EAST","u":1200,"v":None,"reason":"Side gate position is not assumed to be at wall midpoint; map historic southward offset."},
            "Xihuamen_west": {"status":"MAP_OVERLAY_REQUIRED","wall_side":"WEST","u":0,"v":None,"reason":"Side gate position is not assumed to be at wall midpoint; map historic southward offset."}
        }
    elif args.u is not None and args.v is not None:
        out = transform(args.u, args.v, snap=args.snap)
    else:
        ap.error("provide --u and --v, or use --gates")
    print(json.dumps(out, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
