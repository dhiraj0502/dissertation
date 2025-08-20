import os
import sys

# Add Drain parser folder to sys.path dynamically
sys.path.append(os.path.join(os.getcwd(), "logparser", "logparser", "Drain"))
from Drain import LogParser

LOG_FILE = "HDFS_2k.log"   # input log file (unstructured)
PARSED_DIR = "./parsed"

def parse_logs():
    print("Parsing logs with Drain...")

    os.makedirs(PARSED_DIR, exist_ok=True)
    parser = LogParser(
        log_format="<Date> <Time> <Pid> <Level> <Component>: <Content>",
        indir=".",                 # input directory
        outdir=PARSED_DIR,         # output directory
        depth=4,
        st=0.4,
        rex=[]
    )
    parser.parse(LOG_FILE)
    print("Logs parsed and saved.")

if __name__ == "__main__":
    parse_logs()
