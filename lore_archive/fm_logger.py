import datetime

def fm_log_inference(input_data, result, rule_id):
    timestamp = datetime.datetime.now().isoformat()
    log_entry = {
        "timestamp": timestamp,
        "input": input_data,
        "result": result,
        "rule_id": rule_id
    }
def log_poem(poem_data, node_id=None, pulse_id=None):
    entry = {
        "type": "poetic_output",
        "timestamp": poem_data["timestamp"],
        "mood": poem_data["mood"],
        "tone": poem_data["tone"],
        "content": poem_data["poem"],
        "node_id": node_id,
        "pulse_id": pulse_id
    }
    write_to_log(entry)


    print(f"[fm-log] {log_entry}")
    # Future: write to file or Ceph