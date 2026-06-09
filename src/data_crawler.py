#!/usr/bin/env python3
"""
政府采购数据爬取脚本
Government Procurement Data Crawler

数据源：
1. 中国政府采购网 (http://www.ccgp.gov.cn)
2. 各省公共资源交易平台

注意：
- 遵守robots.txt规则
- 添加适当延时避免被封
- 仅用于学术研究
"""

import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import json
import os
import re
from datetime import datetime, timedelta
import random
from urllib.parse import urljoin, quote
import logging

# 设置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('data/crawler.log', encoding='utf-8'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class GovernmentProcurementCrawler:
    """政府采购数据爬虫"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
        })

        # 基础URL
        self.base_urls = {
            'ccgp': 'http://www.ccgp.gov.cn',  # 中国政府采购网
            'search': 'http://search.ccgp.gov.cn/bxsearch',  # 搜索接口
        }

        # 数据存储
        self.data_dir = 'data/raw'
        os.makedirs(self.data_dir, exist_ok=True)

        # 延时设置（秒）
        self.delay_range = (2, 5)

    def random_delay(self):
        """随机延时，避免被封"""
        delay = random.uniform(*self.delay_range)
        time.sleep(delay)

    def search_projects(self, keyword='', province='', start_date='', end_date='', page=1):
        """
        搜索政府采购项目

        参数：
            keyword: 搜索关键词
            province: 省份代码
            start_date: 开始日期 (YYYY-MM-DD)
            end_date: 结束日期 (YYYY-MM-DD)
            page: 页码

        返回：
            项目列表
        """
        logger.info(f"搜索项目: 关键词={keyword}, 省份={province}, 日期={start_date}~{end_date}, 页码={page}")

        # 搜索参数（基于实际接口，需要根据网站调整）
        params = {
            'keyword': keyword,
            'province': province,
            'startDate': start_date,
            'endDate': end_date,
            'page': page,
            'pageSize': 20,
        }

        try:
            # 注意：这里需要根据实际网站的API调整
            # 以下是一个示例结构
            url = f"{self.base_urls['search']}/search"

            response = self.session.get(url, params=params, timeout=30)
            response.encoding = 'utf-8'

            if response.status_code == 200:
                return self.parse_search_results(response.text)
            else:
                logger.error(f"搜索失败: HTTP {response.status_code}")
                return []

        except Exception as e:
            logger.error(f"搜索异常: {str(e)}")
            return []

    def parse_search_results(self, html):
        """解析搜索结果页面"""
        projects = []

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 查找项目列表（需要根据实际页面结构调整）
            items = soup.find_all('div', class_='list-item')  # 示例class名

            for item in items:
                try:
                    project = {
                        'title': item.find('a', class_='title').get_text(strip=True) if item.find('a', class_='title') else '',
                        'url': item.find('a')['href'] if item.find('a') else '',
                        'publish_date': item.find('span', class_='date').get_text(strip=True) if item.find('span', class_='date') else '',
                        'region': item.find('span', class_='region').get_text(strip=True) if item.find('span', class_='region') else '',
                        'project_type': item.find('span', class_='type').get_text(strip=True) if item.find('span', class_='type') else '',
                    }

                    if project['url']:
                        projects.append(project)

                except Exception as e:
                    logger.warning(f"解析项目失败: {str(e)}")
                    continue

        except Exception as e:
            logger.error(f"解析页面失败: {str(e)}")

        return projects

    def get_project_detail(self, url):
        """
        获取项目详情页

        参数：
            url: 项目详情页URL

        返回：
            项目详细信息字典
        """
        logger.info(f"获取项目详情: {url}")

        try:
            self.random_delay()

            response = self.session.get(url, timeout=30)
            response.encoding = 'utf-8'

            if response.status_code == 200:
                return self.parse_project_detail(response.text, url)
            else:
                logger.error(f"获取详情失败: HTTP {response.status_code}")
                return None

        except Exception as e:
            logger.error(f"获取详情异常: {str(e)}")
            return None

    def parse_project_detail(self, html, url):
        """解析项目详情页面"""
        detail = {
            'url': url,
            'crawl_time': datetime.now().isoformat(),
        }

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 解析项目基本信息（需要根据实际页面结构调整）
            # 以下是示例结构

            # 项目编号
            project_no = soup.find('td', text=re.compile('项目编号'))
            if project_no:
                detail['project_no'] = project_no.find_next_sibling('td').get_text(strip=True)

            # 项目名称
            project_name = soup.find('td', text=re.compile('项目名称'))
            if project_name:
                detail['project_name'] = project_name.find_next_sibling('td').get_text(strip=True)

            # 采购人
            purchaser = soup.find('td', text=re.compile('采购人'))
            if purchaser:
                detail['purchaser'] = purchaser.find_next_sibling('td').get_text(strip=True)

            # 代理机构
            agency = soup.find('td', text=re.compile('代理机构'))
            if agency:
                detail['agency'] = agency.find_next_sibling('td').get_text(strip=True)

            # 预算金额
            budget = soup.find('td', text=re.compile('预算'))
            if budget:
                budget_text = budget.find_next_sibling('td').get_text(strip=True)
                # 提取数字
                budget_match = re.search(r'[\d,.]+', budget_text)
                if budget_match:
                    detail['budget'] = float(budget_match.group().replace(',', ''))

            # 中标金额
            winning_bid = soup.find('td', text=re.compile('中标金额|成交金额'))
            if winning_bid:
                bid_text = winning_bid.find_next_sibling('td').get_text(strip=True)
                bid_match = re.search(r'[\d,.]+', bid_text)
                if bid_match:
                    detail['winning_bid'] = float(bid_match.group().replace(',', ''))

            # 中标供应商
            winner = soup.find('td', text=re.compile('中标供应商|成交供应商'))
            if winner:
                detail['winner'] = winner.find_next_sibling('td').get_text(strip=True)

            # 公告日期
            publish_date = soup.find('td', text=re.compile('公告日期'))
            if publish_date:
                detail['publish_date'] = publish_date.find_next_sibling('td').get_text(strip=True)

            # 项目内容（正文）
            content_div = soup.find('div', class_='content') or soup.find('div', class_='project-content')
            if content_div:
                detail['content'] = content_div.get_text(strip=True)[:1000]  # 只取前1000字符

        except Exception as e:
            logger.error(f"解析详情失败: {str(e)}")

        return detail

    def crawl_province_platform(self, province_code, start_date, end_date):
        """
        爬取省级公共资源交易平台

        参数：
            province_code: 省份代码
            start_date: 开始日期
            end_date: 结束日期
        """
        logger.info(f"爬取省级平台: {province_code}")

        # 省级平台URL映射（示例）
        province_urls = {
            'shandong': 'http://ggzyjy.shandong.gov.cn',
            'jiangsu': 'http://ggzy.jiangsu.gov.cn',
            'zhejiang': 'http://ggzy.zj.gov.cn',
            'guangdong': 'http://www.gdgpo.gov.cn',
            # 可以添加更多省份
        }

        if province_code not in province_urls:
            logger.warning(f"不支持的省份: {province_code}")
            return []

        base_url = province_urls[province_code]
        projects = []

        try:
            # 这里需要根据各省平台的具体结构编写爬取逻辑
            # 以下是通用框架

            # 1. 访问列表页
            # 2. 解析列表
            # 3. 访问详情页
            # 4. 保存数据

            logger.info(f"省级平台爬取完成: {province_code}, 获取 {len(projects)} 个项目")

        except Exception as e:
            logger.error(f"省级平台爬取失败: {province_code}, {str(e)}")

        return projects

    def save_to_csv(self, data, filename):
        """保存数据到CSV文件"""
        if not data:
            logger.warning("没有数据需要保存")
            return

        filepath = os.path.join(self.data_dir, filename)

        df = pd.DataFrame(data)
        df.to_csv(filepath, index=False, encoding='utf-8-sig')

        logger.info(f"数据已保存: {filepath}, 共 {len(data)} 条记录")

    def save_to_json(self, data, filename):
        """保存数据到JSON文件"""
        if not data:
            logger.warning("没有数据需要保存")
            return

        filepath = os.path.join(self.data_dir, filename)

        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        logger.info(f"数据已保存: {filepath}, 共 {len(data)} 条记录")

    def crawl_sample_data(self, sample_size=100):
        """
        爬取样本数据用于研究

        参数：
            sample_size: 样本数量
        """
        logger.info(f"开始爬取样本数据, 目标数量: {sample_size}")

        all_projects = []

        # 示例：爬取最近3个月的数据
        end_date = datetime.now()
        start_date = end_date - timedelta(days=90)

        provinces = ['shandong', 'jiangsu', 'zhejiang', 'guangdong']

        for province in provinces:
            try:
                projects = self.crawl_province_platform(
                    province,
                    start_date.strftime('%Y-%m-%d'),
                    end_date.strftime('%Y-%m-%d')
                )

                all_projects.extend(projects)

                if len(all_projects) >= sample_size:
                    break

                self.random_delay()

            except Exception as e:
                logger.error(f"爬取省份失败: {province}, {str(e)}")
                continue

        # 保存数据
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        self.save_to_json(all_projects, f'procurement_data_{timestamp}.json')
        self.save_to_csv(all_projects, f'procurement_data_{timestamp}.csv')

        logger.info(f"样本数据爬取完成, 实际数量: {len(all_projects)}")

        return all_projects[:sample_size]


def main():
    """主函数"""
    logger.info("=" * 60)
    logger.info("政府采购数据爬虫启动")
    logger.info("=" * 60)

    # 创建爬虫实例
    crawler = GovernmentProcurementCrawler()

    # 爬取样本数据
    # 注意：实际运行前需要：
    # 1. 检查目标网站的robots.txt
    # 2. 了解具体的数据接口和页面结构
    # 3. 调整解析逻辑
    # 4. 遵守法律法规和网站使用条款

    logger.info("警告：这是一个示例爬虫框架")
    logger.info("实际使用前需要根据目标网站调整代码")
    logger.info("请确保遵守相关法律法规和网站使用条款")

    # 示例：爬取少量样本
    # projects = crawler.crawl_sample_data(sample_size=100)

    logger.info("爬虫结束")


if __name__ == '__main__':
    main()
