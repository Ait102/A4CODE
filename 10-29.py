def calc(f) #возвращать (дозу г на голову, расход г на стадо, статус)
try:
    group, strees, heads = f["group"], f["stress"], int(f["heads"])
    age, weight, base, limit, step = (float(f[k]) for k in (
        "age_m", "weight_kg", "base_g_per_100kg", "max_g_day", "step_g_per_100kg"))
except (KeyError, ValueError):
    return 0, 0, "ERR_INPUT"
if (group not in ("CALF", "BEEF", "DAIRY") or strees not in ("0", "1")
    or not math.isfinite(age + weight + base + limit + step)
    or heads < 1 or weight <= 0 or age < 0 or step <= 0
    or base < 0 or limit < 0):
    return 0, 0, "ERR_INPUT"
if group == "CALF" and age < 3:
    return 0, 0, "ERR_AGE"      #телятам до 3 мес. не назначают
coef = 1.15 if group == "BEEF" and strees == "1" else 1.0
raw = weight / 100 * base * coef # сырная суточная норма г
status = "CAPPED" if raw > limit else "OK"
does = math.floor(min(raw, limit) / step + 1e-9) * step #округляем вниз
return round(does, 2), round(does * heads, 2), status