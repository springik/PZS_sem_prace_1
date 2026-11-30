import wfdb

DATA_PATH = "./data_sets/stress-recognition-in-automobile-drivers-1.0.0"

def read_data(data_dir_path=DATA_PATH, visualize=True):
    record_names = list()
    with open(f"{data_dir_path}/RECORDS", "r") as file:
        for line in file:
            record_names.append(line.strip())

    print(f"Got data sample names: {record_names}")

    records = list()

    for record_name in record_names:
        record = wfdb.read_record(f"{data_dir_path}/{record_name}.dat")
        records.append(record)
        if visualize: wfdb.plot_wfdb(record)