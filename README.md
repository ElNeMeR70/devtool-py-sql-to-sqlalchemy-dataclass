# devtool-py-sql-to-sqlalchemy-dataclass — SQL CREATE TABLE to SQLAlchemy 2.0, Dataclass & TypeScript Mapper

> Parses SQL DDL CREATE TABLE statements and emits typed Python @dataclass definitions and SQLAlchemy 2.0 Mapped[] ORM models.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-3776AB.svg)](https://www.python.org/)
[![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero-success.svg)](#)

## Overview | نظرة عامة
**EN:** Parses SQL DDL CREATE TABLE statements and emits typed Python @dataclass definitions and SQLAlchemy 2.0 Mapped[] ORM models.

**AR (محول جداول SQL إلى نماذج SQLAlchemy 2.0 و Python Dataclasses):** يحوّل جمل إنشاء الجداول CREATE TABLE تلقائياً إلى نماذج SQLAlchemy 2.0 الحديثة وكلاسات بايثون المهيكلة.

## Quick Start | التشغيل السريع
```bash
git clone https://github.com/ElNeMeR70/devtool-py-sql-to-sqlalchemy-dataclass.git
cd devtool-py-sql-to-sqlalchemy-dataclass
python core.py "CREATE TABLE projects (id INT PRIMARY KEY, title TEXT);"
```

## Run Unit Tests | تشغيل الاختبارات
```bash
python -m unittest discover -v
```

## Author
**Eng. Mahmoud Bek ElNemer** (`@ElNeMeR70`) — [ElNeMeR Mega Hub](https://elnemer-ai.com/megahub/tool.php?name=devtool-py-sql-to-sqlalchemy-dataclass)
