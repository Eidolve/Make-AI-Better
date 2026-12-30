"""The five task tools share the same selection rules as the offline guide."""
try:
    from . import practice as p
except ImportError:
    import practice as p


def enum(keys):
    return {"type": "string", "enum": list(keys)}


def many(keys):
    return {"type": "array", "items": enum(keys), "uniqueItems": True}


LANG = enum(("en", "zh-CN"))
OBJECT = enum(["auto", *p.GUIDE["object"]])
MODE = enum(["auto", *p.GUIDE["mode"]])
TEXT = {"type": "string"}
TASK = {"domain_object": OBJECT, "aim": enum(["auto", *p.GUIDE["aim"]])}

ENTRIES = {
    "frame_mission": (p.frame, "Draft guidance for a task. Choose one mode. Review used and omitted additions. Use language zh-CN for Chinese.",
                      ["raw_request"], dict(TASK, raw_request=TEXT, agency_mode=MODE, focus=many(p.GUIDE["focus"]),
                                            corrections=many(p.FIXES), methods={"type": "array", "items": {"type": "integer", "minimum": 1, "maximum": len(p.CARDS)}})),
    "diagnose_and_rescue": (p.rescue, "Suggest a course correction from observed failures. Optional suspect_pathology takes F01 to F24 codes.",
                            ["trajectory_summary"], dict(TASK, trajectory_summary=TEXT, agency_mode=MODE,
                                                         repeated_errors=TEXT, suspect_pathology=many(p.FIXES))),
    "derive_scale_breakthrough": (p.breakthrough, "Derive a target cost or time budget at fixed workload and quality. No speedup is measured.",
                                  ["current_bottleneck", "target_multiplier"],
                                  dict(current_bottleneck=TEXT, target_multiplier={"type": "number", "exclusiveMinimum": 1},
                                       baseline={"type": "number", "exclusiveMinimum": 0}, unit=TEXT,
                                       domain_object=enum(p.GUIDE["focusObjects"]["ambition"]))),
    "extract_canonical_mechanism": (p.exemplar, "Suggest a structural comparison and relevant method cards for the stated creative or technical difficulty.",
                                    ["problem_tension"], dict(problem_tension=TEXT, domain_object=OBJECT)),
    "audit_completion_and_anti_goodhart": (p.completion, "Propose a test of the actual result and a shortcut to rule out. Does not inspect files or certify completion.",
                                           ["deliverable"], dict(TASK, deliverable=TEXT, verification_evidence=TEXT))
}


def listing():
    return [{"name": name, "description": desc, "annotations": {"readOnlyHint": True},
             "inputSchema": {"type": "object", "additionalProperties": False, "required": required,
                             "properties": dict(props, language=LANG)}}
            for name, (_, desc, required, props) in ENTRIES.items()]


def call(name, args):
    fn, _, required, props = ENTRIES[name]
    for key in required:
        if key not in args:
            raise ValueError(f"Missing {key}")
    for key, value in args.items():
        spec = LANG if key == "language" else props.get(key)
        if not spec or not valid(value, spec):
            raise ValueError(f"Invalid {key}. See tools/list for accepted values.")
    return fn(**args)


def valid(value, spec):
    if "enum" in spec:
        return value in spec["enum"]
    if spec["type"] == "array":
        return isinstance(value, list) and all(valid(v, spec["items"]) for v in value)
    if spec["type"] == "integer":
        return type(value) is int and spec["minimum"] <= value <= spec["maximum"]
    if spec["type"] == "number":
        return type(value) in (int, float) and value > spec["exclusiveMinimum"]
    return isinstance(value, str)
