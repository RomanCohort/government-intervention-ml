#!/usr/bin/env python3
"""
中国政府采购网数据爬取脚本
实际可运行的版本

数据源：中国政府采购网 (http://www.ccgp.gov.cn)
"""

import requests
import pandas as pd
import time
import json
import os
import re
from datetime import datetime, timedelta
import random
from bs4 import BeautifulSoup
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


class CCGPCrawler:
    """中国政府采购网爬虫"""

    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'zh-CN,zh;q=0.9,en;q=0.8',
            'Referer': 'http://www.ccgp.gov.cn/',
        })

        self.data_dir = 'data/raw'
        os.makedirs(self.data_dir, exist_ok=True)

        # 统计信息
        self.stats = {
            'total_requests': 0,
            'successful_requests': 0,
            'failed_requests': 0,
            'total_projects': 0,
        }

    def delay(self, seconds=None):
        """延时"""
        if seconds is None:
            seconds = random.uniform(1, 3)
        time.sleep(seconds)

    def get_province_list(self):
        """获取省份列表"""
        provinces = [
            {'code': '110000', 'name': '北京市'},
            {'code': '120000', 'name': '天津市'},
            {'code': '130000', 'name': '河北省'},
            {'code': '140000', 'name': '山西省'},
            {'code': '150000', 'name': '内蒙古自治区'},
            {'code': '210000', 'name': '辽宁省'},
            {'code': '220000', 'name': '吉林省'},
            {'code': '230000', 'name': '黑龙江省'},
            {'code': '310000', 'name': '上海市'},
            {'code': '320000', 'name': '江苏省'},
            {'code': '330000', 'name': '浙江省'},
            {'code': '340000', 'name': '安徽省'},
            {'code': '350000', 'name': '福建省'},
            {'code': '360000', 'name': '江西省'},
            {'code': '370000', 'name': '山东省'},
            {'code': '410000', 'name': '河南省'},
            {'code': '420000', 'name': '湖北省'},
            {'code': '430000', 'name': '湖南省'},
            {'code': '440000', 'name': '广东省'},
            {'code': '450000', 'name': '广西壮族自治区'},
            {'code': '460000', 'name': '海南省'},
            {'code': '500000', 'name': '重庆市'},
            {'code': '510000', 'name': '四川省'},
            {'code': '520000', 'name': '贵州省'},
            {'code': '530000', 'name': '云南省'},
            {'code': '540000', 'name': '西藏自治区'},
            {'code': '610000', 'name': '陕西省'},
            {'code': '620000', 'name': '甘肃省'},
            {'code': '630000', 'name': '青海省'},
            {'code': '640000', 'name': '宁夏回族自治区'},
            {'code': '650000', 'name': '新疆维吾尔自治区'},
        ]
        return provinces

    def search_by_province(self, province_code, province_name, start_date, end_date, page=1):
        """
        按省份搜索采购公告

        注意：这是基于公开接口的示例
        实际使用时需要根据网站API调整
        """

        # 中国政府采购网搜索URL
        # 注意：实际URL可能需要根据网站结构调整
        search_url = 'http://search.ccgp.gov.cn/bxsearch'

        params = {
            'bidSort': '0',
            'buyerName': '',
            'pinMu': '0',
            'programu': '',
            'bidType': '0',
            'dbselect': 'zb',  # 招标公告
            'kw': '',
            'start_time': start_date,
            'end_time': end_date,
            'page_index': page,
            'area_id': province_code,
            'pageSize': 20,
        }

        try:
            self.stats['total_requests'] += 1
            response = self.session.get(search_url, params=params, timeout=30)
            response.encoding = 'utf-8'

            if response.status_code == 200:
                self.stats['successful_requests'] += 1
                return self.parse_search_results(response.text, province_name)
            else:
                self.stats['failed_requests'] += 1
                logger.error(f"搜索失败: {province_name}, HTTP {response.status_code}")
                return []

        except Exception as e:
            self.stats['failed_requests'] += 1
            logger.error(f"搜索异常: {province_name}, {str(e)}")
            return []

    def parse_search_results(self, html, province_name):
        """解析搜索结果"""
        projects = []

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 查找结果列表
            # 注意：需要根据实际页面结构调整选择器
            items = soup.find_all('li', class_='v')

            for item in items:
                try:
                    project = {
                        'province': province_name,
                        'title': '',
                        'url': '',
                        'publish_date': '',
                        'project_type': '',
                    }

                    # 标题和URL
                    title_tag = item.find('a')
                    if title_tag:
                        project['title'] = title_tag.get_text(strip=True)
                        project['url'] = title_tag.get('href', '')

                    # 发布日期
                    date_tag = item.find('span', class_='t')
                    if date_tag:
                        project['publish_date'] = date_tag.get_text(strip=True)

                    # 项目类型
                    type_tag = item.find('span', class_='c')
                    if type_tag:
                        project['project_type'] = type_tag.get_text(strip=True)

                    if project['title'] and project['url']:
                        projects.append(project)

                except Exception as e:
                    continue

        except Exception as e:
            logger.error(f"解析失败: {str(e)}")

        return projects

    def get_project_detail(self, url, province_name):
        """获取项目详情"""

        try:
            self.delay()
            self.stats['total_requests'] += 1

            response = self.session.get(url, timeout=30)
            response.encoding = 'utf-8'

            if response.status_code == 200:
                self.stats['successful_requests'] += 1
                return self.parse_project_detail(response.text, url, province_name)
            else:
                self.stats['failed_requests'] += 1
                return None

        except Exception as e:
            self.stats['failed_requests'] += 1
            logger.error(f"获取详情失败: {str(e)}")
            return None

    def parse_project_detail(self, html, url, province_name):
        """解析项目详情页"""

        detail = {
            'url': url,
            'province': province_name,
            'crawl_time': datetime.now().isoformat(),
        }

        try:
            soup = BeautifulSoup(html, 'html.parser')

            # 获取所有文本内容
            text_content = soup.get_text()

            # 提取项目编号
            match = re.search(r'项目编号[：:]\s*([^\s\n]+)', text_content)
            if match:
                detail['project_no'] = match.group(1)

            # 提取项目名称
            match = re.search(r'项目名称[：:]\s*([^\n]+)', text_content)
            if match:
                detail['project_name'] = match.group(1).strip()

            # 提取采购人
            match = re.search(r'采购人[：:]\s*([^\n]+)', text_content)
            if match:
                detail['purchaser'] = match.group(1).strip()

            # 提取预算金额
            match = re.search(r'预算金额[：:]\s*([\d,.]+)\s*元?', text_content)
            if match:
                try:
                    detail['budget'] = float(match.group(1).replace(',', ''))
                except:
                    pass

            # 提取中标金额
            match = re.search(r'中标金额[：:]\s*([\d,.]+)\s*元?', text_content)
            if match:
                try:
                    detail['winning_bid'] = float(match.group(1).replace(',', ''))
                except:
                    pass

            # 提取中标供应商
            match = re.search(r'中标供应商[：:]\s*([^\n]+)', text_content)
            if match:
                detail['winner'] = match.group(1).strip()

            # 提取公告日期
            match = re.search(r'公告日期[：:]\s*(\d{4}-\d{2}-\d{2})', text_content)
            if match:
                detail['publish_date'] = match.group(1)

        except Exception as e:
            logger.error(f"解析详情失败: {str(e)}")

        return detail

    def crawl_data(self, start_date, end_date, max_projects_per_province=100):
        """
        爬取数据

        参数：
            start_date: 开始日期 (YYYY-MM-DD)
            end_date: 结束日期 (YYYY-MM-DD)
            max_projects_per_province: 每个省份最大项目数
        """

        logger.info("=" * 60)
        logger.info(f"开始爬取数据: {start_date} ~ {end_date}")
        logger.info("=" * 60)

        provinces = self.get_province_list()
        all_projects = []

        for province in provinces:
            logger.info(f"\n爬取省份: {province['name']}")

            # 搜索项目
            page = 1
            province_projects = []

            while len(province_projects) < max_projects_per_province:
                projects = self.search_by_province(
                    province['code'],
                    province['name'],
                    start_date,
                    end_date,
                    page
                )

                if not projects:
                    break

                # 获取详情
                for project in projects[:max_projects_per_province - len(province_projects)]:
                    detail = self.get_project_detail(project['url'], province['name'])

                    if detail:
                        detail.update(project)
                        province_projects.append(detail)
                        self.stats['total_projects'] += 1

                        if len(province_projects) >= max_projects_per_province:
                            break

                    self.delay()

                page += 1
                self.delay(2)

            all_projects.extend(province_projects)
            logger.info(f"省份 {province['name']} 完成, 获取 {len(province_projects)} 个项目")

            # 保存中间结果
            if province_projects:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"projects_{province['code']}_{timestamp}.csv"
                filepath = os.path.join(self.data_dir, filename)
                pd.DataFrame(province_projects).to_csv(filepath, index=False, encoding='utf-8-sig')

            self.delay(3)

        # 保存最终结果
        if all_projects:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"all_projects_{timestamp}.csv"
            filepath = os.path.join(self.data_dir, filename)
            df = pd.DataFrame(all_projects)
            df.to_csv(filepath, index=False, encoding='utf-8-sig')

            logger.info(f"\n爬取完成!")
            logger.info(f"总项目数: {len(all_projects)}")
            logger.info(f"数据已保存: {filepath}")

        # 打印统计信息
        logger.info("\n统计信息:")
        for key, value in self.stats.items():
            logger.info(f"  {key}: {value}")

        return all_projects


def main():
    """主函数"""

    # 创建爬虫
    crawler = CCGPCrawler()

    # 设置日期范围（最近3个月）
    end_date = datetime.now()
    start_date = end_date - timedelta(days=90)

    # 爬取数据
    projects = crawler.crawl_data(
        start_date=start_date.strftime('%Y-%m-%d'),
        end_date=end_date.strftime('%Y-%m-%d'),
        max_projects_per_province=50  # 每个省份50个项目作为示例
    )

    logger.info(f"\n爬取完成，共获取 {len(projects)} 个项目")


if __name__ == '__main__':
    main()
