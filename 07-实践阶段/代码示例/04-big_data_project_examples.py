#!/usr/bin/env python
# -*- coding: utf-8 -*-

"""
大数据处理项目代码示例

本文件包含大数据处理的核心代码示例，涵盖：
1. Hadoop和Spark环境配置
2. 数据ETL流程实现
3. 分布式数据处理与分析
4. 大数据项目实战案例

使用方法：
1. 确保已安装Hadoop和Spark环境
2. 安装必要的依赖：pip install pyspark pandas matplotlib
3. 运行特定功能：python 04-big_data_project_examples.py [功能名]
"""

import os
import sys
import json
import argparse
import pandas as pd
import matplotlib.pyplot as plt
from pyspark.sql import SparkSession
from pyspark.sql.functions import *
from pyspark.sql.types import *
from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml.clustering import KMeans
from pyspark.ml import Pipeline

class BigDataProcessingExamples:
    """大数据处理示例类，包含各种大数据处理功能的实现"""
    
    def __init__(self):
        """初始化SparkSession和配置环境"""
        # 创建SparkSession
        self.spark = SparkSession.builder \
            .appName("BigDataProcessingExamples") \
            .config("spark.sql.warehouse.dir", "/user/hive/warehouse") \
            .config("spark.executor.memory", "4g") \
            .config("spark.driver.memory", "2g") \
            .config("spark.sql.shuffle.partitions", "200") \
            .enableHiveSupport() \
            .getOrCreate()
        
        # 设置日志级别
        self.spark.sparkContext.setLogLevel("WARN")
        
        # 打印初始化信息
        print("\n=== 大数据处理示例初始化成功 ===")
        print(f"Spark版本: {self.spark.version}")
        print(f"应用程序ID: {self.spark.sparkContext.applicationId}")
        print(f"运行模式: {self.spark.sparkContext.master}")
        print("==============================\n")
    
    def generate_sample_data(self, output_dir="sample_data"):
        """
        生成示例数据集，用于演示大数据处理功能
        
        参数:
            output_dir: 输出目录路径
        
        返回:
            str: 生成的数据文件路径
        """
        print("生成示例数据...")
        
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        # 生成用户数据
        users_data = [
            (1, "张三", "male", 28, "北京市", "13800138001"),
            (2, "李四", "male", 35, "上海市", "13800138002"),
            (3, "王五", "female", 25, "广州市", "13800138003"),
            (4, "赵六", "female", 30, "深圳市", "13800138004"),
            (5, "钱七", "male", 40, "杭州市", "13800138005")
        ]
        
        users_schema = StructType([
            StructField("user_id", IntegerType(), True),
            StructField("username", StringType(), True),
            StructField("gender", StringType(), True),
            StructField("age", IntegerType(), True),
            StructField("city", StringType(), True),
            StructField("phone", StringType(), True)
        ])
        
        users_df = self.spark.createDataFrame(users_data, schema=users_schema)
        users_df.write.mode("overwrite").csv(os.path.join(output_dir, "users"), header=True)
        
        # 生成产品数据
        products_data = [
            (101, "iPhone 13", "电子产品", 5999.00, "Apple"),
            (102, "MacBook Pro", "电子产品", 11999.00, "Apple"),
            (103, "华为 Mate 40", "电子产品", 4999.00, "华为"),
            (104, "小米 12", "电子产品", 3999.00, "小米"),
            (105, "Python编程从入门到精通", "图书", 89.00, "人民邮电出版社"),
            (106, "Java核心技术", "图书", 129.00, "机械工业出版社"),
            (107, "大数据技术原理与应用", "图书", 99.00, "清华大学出版社")
        ]
        
        products_schema = StructType([
            StructField("product_id", IntegerType(), True),
            StructField("product_name", StringType(), True),
            StructField("category", StringType(), True),
            StructField("price", DoubleType(), True),
            StructField("brand", StringType(), True)
        ])
        
        products_df = self.spark.createDataFrame(products_data, schema=products_schema)
        products_df.write.mode("overwrite").csv(os.path.join(output_dir, "products"), header=True)
        
        # 生成用户行为数据
        import random
        from datetime import datetime, timedelta
        
        # 生成日期范围
        start_date = datetime(2023, 6, 1)
        end_date = datetime(2023, 6, 30)
        date_range = [start_date + timedelta(days=x) for x in range((end_date-start_date).days + 1)]
        
        # 页面类型
        page_types = ["product_detail", "category", "cart", "checkout", "order", "search", "homepage"]
        
        # IP地址池
        ip_pool = [f"192.168.{i}.{j}" for i in range(1, 10) for j in range(1, 255)]
        
        # 生成行为数据
        behavior_data = []
        for user_id in range(1, 6):
            for _ in range(500):  # 每个用户生成500条行为数据
                date = random.choice(date_range)
                timestamp = date + timedelta(hours=random.randint(0, 23), 
                                           minutes=random.randint(0, 59), 
                                           seconds=random.randint(0, 59))
                
                page_type = random.choice(page_types)
                product_id = None
                request = "GET "
                
                if page_type == "product_detail":
                    product_id = random.randint(101, 107)
                    request += f"/product/{product_id} HTTP/1.1"
                elif page_type == "category":
                    category_id = random.randint(1, 10)
                    request += f"/category/{category_id} HTTP/1.1"
                elif page_type == "cart":
                    request += "/cart/ HTTP/1.1"
                elif page_type == "checkout":
                    request += "/checkout/ HTTP/1.1"
                elif page_type == "order":
                    request += "/order/ HTTP/1.1"
                elif page_type == "search":
                    keywords = random.choice(["手机", "电脑", "编程", "大数据", "人工智能"])
                    request += f"/search?keyword={keywords} HTTP/1.1"
                elif page_type == "homepage":
                    request += "/ HTTP/1.1"
                
                # 构造日志行
                log_entry = {
                    "ip": random.choice(ip_pool),
                    "timestamp": timestamp.strftime("%d/%b/%Y:%H:%M:%S +0800"),
                    "request": request,
                    "status": 200,
                    "size": random.randint(100, 10000),
                    "referer": "https://www.example.com",
                    "user_agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4664.110 Safari/537.36",
                    "user_id": user_id,
                    "product_id": product_id,
                    "page_type": page_type
                }
                
                behavior_data.append(log_entry)
        
        # 保存为JSON格式
        behavior_file = os.path.join(output_dir, "user_behaviors.json")
        with open(behavior_file, "w", encoding="utf-8") as f:
            for entry in behavior_data:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        
        print(f"示例数据生成完成！输出目录: {output_dir}")
        return output_dir
    
    def basic_data_operations(self, input_dir="sample_data"):
        """
        演示基础的数据操作功能
        
        参数:
            input_dir: 输入数据目录路径
        """
        print("执行基础数据操作...")
        
        # 读取用户数据
        users_df = self.spark.read.csv(os.path.join(input_dir, "users"), header=True, inferSchema=True)
        print("\n用户数据前5行:")
        users_df.show(5)
        
        # 读取产品数据
        products_df = self.spark.read.csv(os.path.join(input_dir, "products"), header=True, inferSchema=True)
        print("\n产品数据前5行:")
        products_df.show(5)
        
        # 读取用户行为数据
        behaviors_df = self.spark.read.json(os.path.join(input_dir, "user_behaviors.json"))
        print("\n用户行为数据前5行:")
        behaviors_df.show(5)
        
        # 数据过滤示例
        print("\n年龄大于30的用户:")
        users_df.filter(users_df.age > 30).show()
        
        # 数据分组统计示例
        print("\n按城市分组的用户数量:")
        users_df.groupBy("city").count().show()
        
        # 数据排序示例
        print("\n按价格降序排序的产品:")
        products_df.orderBy(products_df.price.desc()).show()
        
        # 数据连接示例
        print("\n用户与产品的关联分析:")
        user_product_df = behaviors_df \
            .join(users_df, "user_id") \
            .join(products_df, "product_id") \
            .select("username", "product_name", "category", "price", "page_type", "timestamp")
        user_product_df.show(10)
        
        print("\n基础数据操作完成！")
    
    def data_etl_process(self, input_dir="sample_data", output_dir="etl_output"):
        """
        演示数据ETL（提取、转换、加载）流程
        
        参数:
            input_dir: 输入数据目录路径
            output_dir: ETL结果输出目录路径
        """
        print("执行数据ETL流程...")
        
        # 确保输出目录存在
        os.makedirs(output_dir, exist_ok=True)
        
        # 提取：读取原始数据
        print("1. 数据提取阶段...")
        behaviors_df = self.spark.read.json(os.path.join(input_dir, "user_behaviors.json"))
        products_df = self.spark.read.csv(os.path.join(input_dir, "products"), header=True, inferSchema=True)
        users_df = self.spark.read.csv(os.path.join(input_dir, "users"), header=True, inferSchema=True)
        
        # 转换：数据清洗和转换
        print("2. 数据转换阶段...")
        
        # 转换1：解析时间戳
        transformed_behaviors = behaviors_df \
            .withColumn("event_time", to_timestamp(col("timestamp"), "dd/MMM/yyyy:HH:mm:ss Z")) \
            .withColumn("year", year(col("event_time"))) \
            .withColumn("month", month(col("event_time"))) \
            .withColumn("day", dayofmonth(col("event_time"))) \
            .withColumn("hour", hour(col("event_time")))
        
        # 转换2：过滤无效数据
        filtered_behaviors = transformed_behaviors \
            .filter(col("status") == 200) \
            .filter(col("user_id").isNotNull())
        
        # 转换3：添加用户和产品信息
        enriched_behaviors = filtered_behaviors \
            .join(users_df, "user_id") \
            .join(products_df, "product_id", "left_outer")
        
        # 转换4：计算访问时长（示例计算，实际应基于前后事件）
        final_df = enriched_behaviors \
            .withColumn("visit_duration", when(col("page_type") == "product_detail", 60).otherwise(30)) \
            .select(
                "user_id", "username", "gender", "age", "city",
                "product_id", "product_name", "category", "price",
                "page_type", "event_time", "year", "month", "day", "hour",
                "ip", "size", "visit_duration"
            )
        
        print("ETL处理后的数据前5行:")
        final_df.show(5)
        
        # 加载：保存处理后的数据
        print("3. 数据加载阶段...")
        
        # 保存为Parquet格式（高效的列式存储）
        parquet_output = os.path.join(output_dir, "processed_data.parquet")
        final_df.write.mode("overwrite").partitionBy("year", "month", "day").parquet(parquet_output)
        print(f"数据已保存为Parquet格式: {parquet_output}")
        
        # 保存为CSV格式（方便查看）
        csv_output = os.path.join(output_dir, "processed_data.csv")
        final_df.limit(1000).write.mode("overwrite").csv(csv_output, header=True)
        print(f"数据已保存为CSV格式（前1000行）: {csv_output}")
        
        print("\n数据ETL流程完成！")
    
    def data_analysis(self, input_dir="etl_output"):
        """
        演示大数据分析功能
        
        参数:
            input_dir: 输入数据目录路径
        """
        print("执行数据分析...")
        
        # 读取处理后的数据
        processed_data = self.spark.read.parquet(os.path.join(input_dir, "processed_data.parquet"))
        
        # 分析1：用户活跃度统计
        print("\n1. 用户活跃度统计:")
        user_activity = processed_data \
            .groupBy("user_id", "username") \
            .agg(
                count("*").alias("total_visits"),
                countDistinct("page_type").alias("page_types_visited"),
                min("event_time").alias("first_visit_time"),
                max("event_time").alias("last_visit_time")
            ) \
            .orderBy(col("total_visits").desc())
        
        user_activity.show()
        
        # 分析2：产品访问统计
        print("\n2. 产品访问统计:")
        product_visits = processed_data \
            .filter(col("product_id").isNotNull()) \
            .groupBy("product_id", "product_name", "category", "price") \
            .agg(
                count("*").alias("visit_count"),
                countDistinct("user_id").alias("unique_users")
            ) \
            .orderBy(col("visit_count").desc())
        
        product_visits.show()
        
        # 分析3：页面类型分布
        print("\n3. 页面类型访问分布:")
        page_type_dist = processed_data \
            .groupBy("page_type") \
            .agg(
                count("*").alias("visit_count"),
                countDistinct("user_id").alias("unique_users")
            ) \
            .orderBy(col("visit_count").desc())
        
        page_type_dist.show()
        
        # 分析4：时间趋势分析
        print("\n4. 日访问量趋势:")
        daily_trend = processed_data \
            .groupBy("year", "month", "day") \
            .agg(
                count("*").alias("total_visits"),
                countDistinct("user_id").alias("unique_users")
            ) \
            .orderBy("year", "month", "day")
        
        daily_trend.show()
        
        # 分析5：用户画像分析
        print("\n5. 用户画像分析（按性别）:")
        gender_analysis = processed_data \
            .groupBy("gender") \
            .agg(
                countDistinct("user_id").alias("user_count"),
                avg("age").alias("avg_age"),
                sum("visit_duration").alias("total_duration")
            )
        
        gender_analysis.show()
        
        print("\n数据分析完成！")
    
    def machine_learning(self, input_dir="etl_output"):
        """
        演示大数据机器学习功能
        
        参数:
            input_dir: 输入数据目录路径
        """
        print("执行机器学习分析...")
        
        # 读取处理后的数据
        processed_data = self.spark.read.parquet(os.path.join(input_dir, "processed_data.parquet"))
        
        # 构建用户特征
        print("\n构建用户特征...")
        user_features = processed_data \
            .groupBy("user_id", "gender", "age", "city") \
            .agg(
                count("*").alias("total_visits"),
                countDistinct("page_type").alias("page_types_visited"),
                avg(when(col("page_type") == "product_detail", 1).otherwise(0)).alias("product_detail_ratio"),
                avg(when(col("page_type") == "cart", 1).otherwise(0)).alias("cart_ratio"),
                avg(when(col("page_type").isin(["checkout", "order"]), 1).otherwise(0)).alias("purchase_ratio")
            )
        
        print("用户特征数据前5行:")
        user_features.show(5)
        
        # 特征向量化
        assembler = VectorAssembler(
            inputCols=["total_visits", "page_types_visited", "product_detail_ratio", "cart_ratio", "purchase_ratio"],
            outputCol="features"
        )
        
        # K-means聚类
        kmeans = KMeans(k=3, seed=1)
        
        # 创建并拟合管道
        pipeline = Pipeline(stages=[assembler, kmeans])
        model = pipeline.fit(user_features)
        
        # 进行预测
        predictions = model.transform(user_features)
        
        # 分析聚类结果
        print("\n聚类结果分析:")
        cluster_analysis = predictions \
            .groupBy("prediction") \
            .agg(
                count("*").alias("cluster_size"),
                avg("total_visits").alias("avg_visits"),
                avg("page_types_visited").alias("avg_page_types"),
                avg("product_detail_ratio").alias("avg_product_detail_ratio"),
                avg("cart_ratio").alias("avg_cart_ratio"),
                avg("purchase_ratio").alias("avg_purchase_ratio")
            )
        
        cluster_analysis.show()
        
        # 可视化聚类结果（使用pandas和matplotlib）
        try:
            print("\n生成聚类结果可视化...")
            pandas_df = predictions.select("user_id", "total_visits", "purchase_ratio", "prediction").toPandas()
            
            plt.figure(figsize=(10, 6))
            colors = ['red', 'blue', 'green']
            for i in range(3):
                cluster_data = pandas_df[pandas_df['prediction'] == i]
                plt.scatter(cluster_data['total_visits'], cluster_data['purchase_ratio'], 
                           c=colors[i], label=f'Cluster {i}', alpha=0.6)
            
            plt.xlabel('总访问量')
            plt.ylabel('购买转化率')
            plt.title('用户聚类分析结果')
            plt.legend()
            plt.grid(True)
            
            # 保存图表
            plt.savefig('cluster_visualization.png')
            print("聚类结果可视化已保存为 cluster_visualization.png")
            
        except Exception as e:
            print(f"可视化过程中出错: {e}")
        
        print("\n机器学习分析完成！")
    
    def distributed_data_processing(self, input_dir="sample_data"):
        """
        演示分布式数据处理功能
        
        参数:
            input_dir: 输入数据目录路径
        """
        print("执行分布式数据处理演示...")
        
        # 读取用户行为数据
        behaviors_df = self.spark.read.json(os.path.join(input_dir, "user_behaviors.json"))
        
        # 设置分区数（演示分布式处理）
        behaviors_df = behaviors_df.repartition(10)  # 重新分区为10个分区
        print(f"数据分区数: {behaviors_df.rdd.getNumPartitions()}")
        
        # 使用缓存优化性能
        behaviors_df.cache()
        
        # 1. 分布式计数
        print("\n1. 分布式计数操作:")
        total_records = behaviors_df.count()
        print(f"总记录数: {total_records}")
        
        # 2. 分布式聚合
        print("\n2. 分布式聚合操作:")
        distributed_agg = behaviors_df \
            .groupBy("page_type") \
            .agg(
                count("*").alias("count"),
                countDistinct("user_id").alias("distinct_users")
            )
        
        distributed_agg.show()
        
        # 3. 分布式排序
        print("\n3. 分布式排序操作:")
        distributed_sort = behaviors_df \
            .orderBy(col("timestamp").desc())
        
        print("排序后的前5条记录:")
        distributed_sort.show(5)
        
        # 4. 自定义分布式函数（UDF）
        print("\n4. 使用自定义分布式函数（UDF）:")
        
        # 定义一个UDF，根据页面类型计算权重
        def calculate_weight(page_type):
            weights = {
                "product_detail": 5,
                "cart": 10,
                "checkout": 15,
                "order": 20,
                "category": 3,
                "search": 2,
                "homepage": 1
            }
            return weights.get(page_type, 0)
        
        # 注册UDF
        weight_udf = udf(calculate_weight, IntegerType())
        
        # 应用UDF
        weighted_df = behaviors_df \
            .withColumn("page_weight", weight_udf(col("page_type")))
        
        print("应用UDF后的前5条记录:")
        weighted_df.select("user_id", "page_type", "page_weight").show(5)
        
        # 5. 分布式连接
        print("\n5. 分布式连接操作:")
        users_df = self.spark.read.csv(os.path.join(input_dir, "users"), header=True, inferSchema=True)
        
        joined_df = behaviors_df.join(users_df, "user_id")
        
        print("连接后的前5条记录:")
        joined_df.select("user_id", "username", "page_type", "timestamp").show(5)
        
        # 释放缓存
        behaviors_df.unpersist()
        
        print("\n分布式数据处理演示完成！")
    
    def big_data_project_case(self):
        """
        大数据项目实战案例：电商用户行为分析
        """
        print("\n=== 大数据项目实战案例：电商用户行为分析 ===")
        
        # 1. 生成示例数据
        print("\n1. 生成示例数据...")
        sample_data_dir = self.generate_sample_data("project_sample_data")
        
        # 2. 执行ETL流程
        print("\n2. 执行数据ETL流程...")
        project_etl_dir = "project_etl_output"
        self.data_etl_process(sample_data_dir, project_etl_dir)
        
        # 3. 数据分析
        print("\n3. 执行深度数据分析...")
        self.data_analysis(project_etl_dir)
        
        # 4. 机器学习分析
        print("\n4. 执行用户聚类分析...")
        self.machine_learning(project_etl_dir)
        
        # 5. 生成分析报告
        print("\n5. 生成分析报告...")
        try:
            # 读取处理后的数据
            processed_data = self.spark.read.parquet(os.path.join(project_etl_dir, "processed_data.parquet"))
            
            # 关键指标计算
            total_users = processed_data.select("user_id").distinct().count()
            total_visits = processed_data.count()
            total_products = processed_data.filter(col("product_id").isNotNull()).select("product_id").distinct().count()
            avg_visits_per_user = total_visits / total_users if total_users > 0 else 0
            
            # 保存报告
            report_content = f"""
# 电商用户行为分析报告

## 总体统计
- 总用户数: {total_users}
- 总访问量: {total_visits}
- 总产品数: {total_products}
- 平均每人访问量: {avg_visits_per_user:.2f}

## 数据分析发现
1. 用户活跃度：从分析结果看，不同用户的活跃度差异较大
2. 产品受欢迎程度：部分产品的访问量显著高于其他产品
3. 页面类型偏好：用户在不同页面类型上的停留时间和访问频率不同
4. 时间趋势：访问量随时间有一定的波动规律
5. 用户聚类：通过机器学习分析，识别出了不同特征的用户群体

## 业务建议
1. 针对高活跃度用户，提供个性化推荐和会员服务
2. 对热门产品进行重点推广和库存保障
3. 优化低转化率页面的用户体验
4. 根据访问时间规律，合理安排营销活动和系统维护
5. 针对不同用户群体，制定差异化的运营策略
"""
            
            with open("ecommerce_analysis_report.md", "w", encoding="utf-8") as f:
                f.write(report_content)
            
            print("分析报告已保存为 ecommerce_analysis_report.md")
            
        except Exception as e:
            print(f"生成报告过程中出错: {e}")
        
        print("\n=== 大数据项目实战案例完成 ===")
    
    def close(self):
        """关闭SparkSession"""
        if self.spark:
            self.spark.stop()
            print("\nSparkSession已关闭。")


def main():
    """主函数，处理命令行参数并执行相应功能"""
    parser = argparse.ArgumentParser(description="大数据处理项目代码示例")
    parser.add_argument("command", choices=[
        "generate_data", "basic_operations", "etl", 
        "analysis", "ml", "distributed", "project_case"
    ], help="要执行的功能")
    
    args = parser.parse_args()
    
    try:
        # 创建示例类实例
        examples = BigDataProcessingExamples()
        
        # 根据命令执行相应功能
        if args.command == "generate_data":
            examples.generate_sample_data()
        elif args.command == "basic_operations":
            examples.basic_data_operations()
        elif args.command == "etl":
            examples.data_etl_process()
        elif args.command == "analysis":
            examples.data_analysis()
        elif args.command == "ml":
            examples.machine_learning()
        elif args.command == "distributed":
            examples.distributed_data_processing()
        elif args.command == "project_case":
            examples.big_data_project_case()
        
    except Exception as e:
        print(f"执行过程中发生错误: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # 关闭资源
        if 'examples' in locals():
            examples.close()


if __name__ == "__main__":
    main()