def fm_evaluate(input_data, rules):
    context = {}
    temperature = input_data.get("temperature")

    for rule in rules:
        condition = rule["condition"]
        try:
            if eval(condition):  # ⚠️ Replace with safe parser later
                exec(rule["action"], {}, context)
                print(f"[fm] Rule triggered: {rule['id']} - {rule['description']}")
        except Exception as e:
            print(f"[fm] Error evaluating rule {rule['id']}: {e}")

    return context