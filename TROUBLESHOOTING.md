# CaptureMoments - Troubleshooting & Support Guide

## Getting Help

### Common Issues & Solutions

---

## ❌ Issue: "ModuleNotFoundError: No module named 'flask'"

**Cause**: Dependencies not installed

**Solutions**:
1. **Windows**:
   ```batch
   venv\Scripts\activate.bat
   pip install -r requirements.txt
   ```

2. **Mac/Linux**:
   ```bash
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **If still failing**:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt --force-reinstall
   ```

---

## ❌ Issue: "Port 5000 already in use"

**Cause**: Another application using port 5000

**Solutions**:

1. **Use different port** - Edit app.py line ~85:
   ```python
   app.run(debug=True, host='0.0.0.0', port=5001)
   ```

2. **Find and stop the process**:
   - **Windows**: 
     ```batch
     netstat -ano | findstr :5000
     taskkill /PID <PID> /F
     ```
   - **Mac/Linux**: 
     ```bash
     lsof -i :5000
     kill -9 <PID>
     ```

---

## ❌ Issue: "Database locked" or "No such table"

**Cause**: Database not initialized or corrupted

**Solutions**:

1. **Recreate database**:
   ```bash
   rm photography_booking.db  # Delete old database
   python populate_sample_data.py
   ```

2. **Reset database**:
   ```bash
   sqlite3 photography_booking.db ".schema"
   python populate_sample_data.py
   ```

---

## ❌ Issue: "No such file or directory: '.env'"

**Cause**: .env file not found

**Solutions**:

1. **Create .env file** - Already created for you. If missing:
   ```bash
   copy .env.example .env  # Windows
   cp .env.example .env    # Mac/Linux
   ```

2. **Verify it exists**:
   ```bash
   ls -la .env  # Mac/Linux
   dir .env     # Windows
   ```

---

## ❌ Issue: "Cannot import name 'db' from 'app'"

**Cause**: Circular import issue

**Solutions**:

1. **Verify imports in models.py**:
   - Should have: `from app import db`

2. **Clear Python cache**:
   ```bash
   find . -type d -name __pycache__ -exec rm -r {} +
   find . -name "*.pyc" -delete
   ```

3. **Reinstall dependencies**:
   ```bash
   pip install --force-reinstall -r requirements.txt
   ```

---

## ❌ Issue: "Template not found" or "jinja2 error"

**Cause**: Template file missing or path incorrect

**Solutions**:

1. **Verify templates exist**:
   - Check: `templates/` directory exists
   - Check: All .html files are present

2. **Clear Flask cache**:
   ```bash
   rm -rf __pycache__
   rm -rf *.pyc
   ```

3. **Restart Flask**:
   ```bash
   # Stop the server (Ctrl+C)
   python app.py
   ```

---

## ❌ Issue: "Static files not loading" (CSS/JavaScript)

**Cause**: Static directory not configured

**Solutions**:

1. **Verify structure**:
   ```
   static/
   ├── css/
   │   └── style.css
   └── js/
       └── script.js
   ```

2. **Clear browser cache**:
   - Hard refresh: Ctrl+Shift+R (Windows) or Cmd+Shift+R (Mac)

3. **Check Flask logs** for any errors

---

## ❌ Issue: "Login page loads but login doesn't work"

**Cause**: Database issue or user credentials wrong

**Solutions**:

1. **Verify sample data loaded**:
   ```bash
   python populate_sample_data.py
   ```

2. **Check correct credentials**:
   - Username: `john_smith`
   - Password: `password123` (exact)

3. **Check database**:
   ```bash
   sqlite3 photography_booking.db "SELECT COUNT(*) FROM users;"
   ```

---

## ❌ Issue: "500 Internal Server Error"

**Cause**: Application error (check logs)

**Solutions**:

1. **Enable debug mode**:
   - Ensure `FLASK_DEBUG=True` in .env

2. **Check terminal output** for error message

3. **Check database connection**:
   ```bash
   python -c "from app import create_app; app = create_app(); print('OK')"
   ```

4. **Restart the application**:
   - Stop (Ctrl+C)
   - Start again: `python app.py`

---

## ❌ Issue: "Booking shows as pending but photographer dashboard empty"

**Cause**: Models not refreshed or session issue

**Solutions**:

1. **Reload page**: Browser refresh (F5)

2. **Logout and login**: Clear session

3. **Restart Flask**: Kill (Ctrl+C) and restart

---

## ✅ Verification Checklist

After setup, verify everything is working:

- [ ] Flask application starts without errors
- [ ] Homepage loads at http://localhost:5000
- [ ] Login page displays correctly
- [ ] Can login with provided credentials
- [ ] Photographer list page loads
- [ ] Can view photographer profiles
- [ ] Dashboard displays correctly
- [ ] CSS/styling loads properly
- [ ] Mobile responsiveness works
- [ ] Sample data is present

---

## 🔧 Debugging Tips

### 1. Enable Verbose Logging
Add to app.py:
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

### 2. Check Database Contents
```bash
sqlite3 photography_booking.db
> SELECT * FROM users LIMIT 5;
> SELECT COUNT(*) FROM photographers;
```

### 3. Test Route Directly
In Python console:
```python
from app import create_app, db
from models import User
app = create_app()
with app.app_context():
    user = User.query.filter_by(username='john_smith').first()
    print(user)
```

### 4. Check Logs
- Look in terminal output for Flask logs
- Check browser console for JavaScript errors (F12)
- Check browser network tab for failed requests

---

## 📞 Getting Help

### Resources
- 📚 Flask Documentation: https://flask.palletsprojects.com/
- 🗄️ SQLAlchemy Docs: https://www.sqlalchemy.org/
- 👥 Stack Overflow: Tag with `flask` or `python`

### When to Seek Help
If you encounter issues not listed here:

1. **Check the logs** - Flask shows detailed error messages
2. **Read the documentation** - See README.md and FEATURES.md
3. **Try the sample code** - Test with provided sample data
4. **Verify file structure** - Ensure all files are in place

---

## 🚀 Performance Tips

### For Development
- Keep `FLASK_DEBUG=True` in .env
- Don't cache CSS/JS during development
- Use SQLite for fast local testing

### For Production
- Set `FLASK_DEBUG=False`
- Use Gunicorn worker pool
- Switch to AWS DynamoDB
- Enable static file caching
- Use CDN for assets

---

## 🔒 Security Checklist

Before deploying to production:

- [ ] Change `SECRET_KEY` in .env
- [ ] Set `FLASK_DEBUG=False`
- [ ] Use strong passwords for test accounts
- [ ] Enable HTTPS/SSL
- [ ] Set up database backups
- [ ] Configure firewall rules
- [ ] Monitor application logs
- [ ] Update dependencies regularly

---

## 📊 Database Maintenance

### Backup Database
```bash
cp photography_booking.db photography_booking.backup.db
```

### Export User Data (CSV)
```bash
sqlite3 photography_booking.db "SELECT * FROM users;" > users.csv
```

### Reset Everything
```bash
rm photography_booking.db
python populate_sample_data.py
```

---

## 💡 Tips & Tricks

### Faster Development
1. Use virtual environment to isolate dependencies
2. Keep terminal window visible for error messages
3. Use browser developer tools (F12) for frontend debugging
4. Create test accounts for different scenarios

### Better Experience
1. Try different sample accounts
2. Create realistic test data
3. Test on mobile devices
4. Explore all admin features

---

## ✅ Quick Validation Test

Run this after setup to verify everything works:

```bash
python -c "
from app import create_app, db
from models import User, Photographer, Booking
app = create_app()
with app.app_context():
    users = User.query.count()
    photographers = Photographer.query.count()
    bookings = Booking.query.count()
    print(f'✓ Database OK')
    print(f'  Users: {users}')
    print(f'  Photographers: {photographers}')
    print(f'  Bookings: {bookings}')
"
```

Expected output:
```
✓ Database OK
  Users: 5
  Photographers: 3
  Bookings: 2
```

---

## 🎓 Learning Resources

### Flask Learning
1. Official Flask Tutorial
2. Flask-SQLAlchemy Documentation
3. Jinja2 Template Engine Guide

### Python Skills
1. Virtual Environments
2. Package Management (pip)
3. Database Design

### Web Development
1. HTML5 Basics
2. CSS3 Styling
3. JavaScript Fundamentals

---

## 📝 Frequently Asked Questions

**Q: Can I use this with PostgreSQL instead of SQLite?**
A: Yes! Change `DATABASE_URL` in .env to PostgreSQL connection string.

**Q: How do I add new photographers?**
A: Register a new account with `is_photographer` checked, then setup profile.

**Q: Can I customize the design?**
A: Yes! Edit `static/css/style.css` for styling changes.

**Q: Is it ready for production?**
A: Yes! Follow deployment guide in README.md for AWS EC2 setup.

**Q: How do I add payment processing?**
A: Integrate Stripe API - see FEATURES.md for enhancement ideas.

---

## 🆘 Emergency Troubleshooting

If all else fails:

1. **Clear everything**:
   ```bash
   rm -rf venv __pycache__ *.pyc photography_booking.db
   ```

2. **Start fresh**:
   ```bash
   python -m venv venv
   venv\Scripts\activate.bat  # or source venv/bin/activate
   pip install -r requirements.txt
   python populate_sample_data.py
   python app.py
   ```

3. **Verify files**: Check all 50+ files are present

---

**Need more help? Check the documentation files or reach out!**

Support Email: info@capturemoments.com
