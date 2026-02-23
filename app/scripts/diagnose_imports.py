try:
    from flask import Flask, render_template, request, redirect, url_for, session, flash
    print("Flask imports OK")
except Exception as e:
    print(f"Flask import FAILED: {e}")

try:
    from flask_mysql_connector import MySQL
    print("flask_mysql_connector import OK")
except Exception as e:
    print(f"flask_mysql_connector import FAILED: {e}")

try:
    from werkzeug.security import generate_password_hash, check_password_hash
    print("werkzeug imports OK")
except Exception as e:
    print(f"werkzeug import FAILED: {e}")
