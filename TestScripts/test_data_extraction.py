import pandas as pd
from sqlalchemy import create_engine
import cx_Oracle
import paramiko
import pytest
from CommonUtilities.utilities import *

import logging

# Logging configution
logging.basicConfig(
    filename="Logs/etljob.log",
    filemode="w" ,
    format = '%(asctime)s-%(levelname)s-%(message)s',
    level = logging.INFO
    )
logger = logging.getLogger(__name__)



class TestDataExtraction:
    def test_DE_from_sales_data_between_source_and_staging(self,connect_to_mysql_database):
        try:
            logger.info("test case execution for sales data extraction for sales data has started...")
            verify_expected_as_file_to_actual_as_database("TestData/sales_data_linux.csv","csv",connect_to_mysql_database,"staging_sales")
            logger.info("test case execution for sales data extraction for sales data has completed...")
        except Exception as e:
            logger.error(f"test case execution for sales data extraction for sales data has failed{e}...")


    def test_DE_from_product_data_between_source_and_staging(self, connect_to_mysql_database):
            try:
                logger.info("test case execution for product data extraction for product data has started...")
                df_expected = pd.read_csv("TestData/product_data.csv")
                query = """select * from staging_product"""
                df_actual = pd.read_sql(query, connect_to_mysql_database)
                assert df_actual.equals(
                    df_expected), "Data extrcation for product between source and staging did not happene correctly"
                logger.info("test case execution for product data extraction for sales data has completed...")
            except Exception as e:
                logger.error(f"test case execution for product data extraction for sales data has failed{e}...")


    def test_DE_from_supplier_data_between_source_and_staging(self, connect_to_mysql_database):
        pass


    def test_DE_from_inventory_data_between_source_and_staging(self, connect_to_mysql_database):
        pass


    def test_DE_from_stores_data_between_source_and_staging(self,connect_to_oracle_database, connect_to_mysql_database,):
        pass
