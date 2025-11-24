import pandas as pd
from sqlalchemy import create_engine
import cx_Oracle
import paramiko

from Configuration.etlconfig import *
import logging

# Logging configution
logging.basicConfig(
    filename="Logs/etljob.log",
    filemode="w" ,
    format = '%(asctime)s-%(levelname)s-%(message)s',
    level = logging.INFO
    )
logger = logging.getLogger(__name__)


def sales_data_from_Linux_server(self):
    # download the sales frile form Linux server to local via SFTP/ssh
    try:
        logger.info("Sales file from Linux server doenload started...")
        ssh_client = paramiko.SSHClient()
        ssh_client.set_missing_host_key_policy(paramiko.AutoAddPolicy)
        ssh_client.connect(hostname,username=username,password=password)
        sftp = ssh_client.open_sftp()
        sftp.get(remote_file_path,local_file_path)
        sftp.close()
        ssh_client.close()
        logger.info("Sales file from Linux server doenload completed...")
    except Exception as e:
        logger.error("Error while donloading the sales file from Linux server.")

def verify_expected_as_file_to_actual_as_database(file_path,file_type,db_engine,table_name):
        if file_type == 'csv':
            df_expected = pd.read_csv(file_path)
        elif file_type == 'json':
            df_expected = pd.read_json(file_path)
        elif file_type == 'xml':
            df_expected = pd.read_xml(file_path,xpath=".//item")
        else:
            raise ValueError(f"unsupported file type passed{file_path}")
        logger.info(f"Expected data in the file is {df_expected}")
        query_actual = f"select * from {table_name}"
        df_actual = pd.read_sql(query_actual,db_engine)
        logger.info(f"Actual data in the file is {df_actual}")
        assert df_actual.equals(df_expected),f"expeected data in {file_path} does not match with actual data in {table_name}"