import wfdb
from wfdb import Record, MultiRecord

DATA_PATH = "./data_sets/stress-recognition-in-automobile-drivers-1.0.0"

def read_data(data_dir_path: str=DATA_PATH, visualize: bool=True) -> list[Record | MultiRecord]:
    record_names = list()
    with open(f"{data_dir_path}/RECORDS", "r") as file:
        for line in file:
            record_names.append(line.strip())

    print(f"Got data sample names: {record_names}")

    records: list[Record | MultiRecord] = list[Record | MultiRecord]()

    for record_name in record_names:
        record: Record | MultiRecord = wfdb.read_record(f"{data_dir_path}/{record_name}.dat")
        records.append(record)
        if visualize: wfdb.plot_wfdb(record)

    return records