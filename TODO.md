# 🎯 FOCUS CHECKLIST - What You Should Do Now

## ✅ IMMEDIATE ACTIONS (Next 30 minutes)

### 1. Get the Application Running
```bash
# Option A: Use the batch file (easiest)
cd C:\Users\praja\OneDrive\Desktop\fullstack-ai-eng
.\start-servers.bat

# Option B: Manual start
# Terminal 1 - Backend:
cd backend
python -m uvicorn main:app --host 127.0.0.1 --port 8001 --timeout-keep-alive 300

# Terminal 2 - Frontend:
cd frontend  
npm run dev
```

**Expected Result:**
- Backend: http://127.0.0.1:8001 (should show {"status": "ok"})
- Frontend: http://localhost:3000 (Next.js page loads)

### 2. Test the Application
```bash
# After servers are running:
python test_app.py
```

**Watch for:**
- Job creation succeeds
- Processing completes in 30-60 seconds
- Products are detected (should be 0-10)
- No 429 rate limit errors (now has retry logic)

### 3. Manual Test via Browser
1. Go to http://localhost:3000
2. Enter: `https://www.youtube.com/watch?v=fwCoVtB6JV8`
3. Click "Process Video"
4. Wait and observe:
   - Status changes: PENDING → PROCESSING → DONE
   - Video player appears
   - Frames grid displays (~36 frames)
   - Products show up (top 10)
   - Each product has: key frame, crop, enhanced version

---

## 🎓 FOR ASSIGNMENT SUBMISSION

### 1. Prepare Demo Evidence
**Take Screenshots of:**
- [ ] Frontend UI with URL input
- [ ] Processing status indicator
- [ ] Video player showing source video
- [ ] Frames grid (all extracted frames)
- [ ] Product display with:
  - Product name
  - Key frame
  - Cropped image
  - Enhanced version
- [ ] Terminal showing backend logs (workflow execution)

**Optional - Record Screen Video (2-3 minutes):**
- Show entering URL
- Watch processing happen
- Navigate through results
- Click to expand images

### 2. Review Documentation
**Files to submit:**
- [ ] `ASSIGNMENT_SUBMISSION.md` - Main submission document ✅ (already created)
- [ ] `README.md` - Technical documentation ✅ (already exists)
- [ ] Source code - Entire project folder
- [ ] Screenshots/demo video

### 3. Test All Assignment Requirements
**Verify each requirement works:**
- [ ] ✅ Video Input: YouTube URL accepted
- [ ] ✅ Key Frame Extraction: Gemini detects products, picks best frames
- [ ] ✅ Image Segmentation: Products cropped from frames
- [ ] ✅ Image Enhancement: Enhancement prompts generated
- [ ] ✅ Frontend Display: All media shown (video, frames, crops, enhanced)

---

## 🔧 IF YOU ENCOUNTER ISSUES

### Issue: Rate Limit (429 errors)
**Solution:** Wait 60 seconds between processing requests
- Free tier: 10 requests/minute
- Now has auto-retry with 60s wait
- Or upgrade to paid tier ($0.002 per request, 1500/min)

### Issue: Backend won't start
```bash
# Check if port is in use:
netstat -ano | findstr :8001

# Kill process on port 8001:
taskkill /F /PID <process_id>

# Try starting again
cd backend
python -m uvicorn main:app --host 127.0.0.1 --port 8001
```

### Issue: Frontend won't start
```bash
# Reinstall dependencies:
cd frontend
rm -rf node_modules
npm install

# Try again:
npm run dev
```

### Issue: No products detected
**Possible causes:**
1. Video has no clear products (try different video)
2. Rate limit hit all 10 frame requests (check logs)
3. Gemini API key invalid

**Best test videos:**
- `https://www.youtube.com/watch?v=fwCoVtB6JV8` (Toast animation - clear objects)
- Product review videos with good lighting
- Unboxing videos with close-up shots

---

## 🚀 OPTIMIZATION PRIORITIES (If you have extra time)

### Priority 1: Handle Rate Limits Better (Done! ✅)
- Added retry logic with 60s wait
- Auto-extracts retry delay from error message
- 3 retry attempts before giving up

### Priority 2: Reduce API Calls Further
Currently: 10 frames analyzed + 10 products enhanced = 20 API calls

**Option A - Reduce to 5 frames:**
```python
# In workflow_nodes.py, line ~73:
if total_frames > 5:  # Changed from 10
    step = total_frames // 5
    sampled_frames = state.frames[::step][:5]
```

**Option B - Skip enhancement temporarily:**
```python
# In workflow_nodes.py, enhancement_node:
def enhancement_node(state: WorkflowState, gemini_client: GeminiClient):
    # Skip enhancement for testing
    for product in state.products:
        product.enhanced_paths = [product.crop_path]  # Use crop as "enhanced"
    return state
```

### Priority 3: Add Progress Indicators
Show which frame is being processed:
```python
print(f"[product_detection] Processing frame {idx}/{total_frames}...")
```

---

## 📝 FINAL CHECKLIST BEFORE SUBMISSION

### Code Quality
- [ ] Remove debug print statements (or keep if useful)
- [ ] Ensure .env file is in .gitignore
- [ ] Remove any hardcoded API keys from code
- [ ] Check all files have proper comments

### Documentation
- [ ] README.md explains how to run
- [ ] ASSIGNMENT_SUBMISSION.md covers all requirements
- [ ] Time spent documented
- [ ] Challenges explained
- [ ] Architecture diagrams included

### Functionality
- [ ] Can process at least one video successfully
- [ ] All 5 LangGraph nodes execute
- [ ] Frontend displays all media types
- [ ] No critical errors in console

### Submission Package
```
fullstack-ai-eng/
├── ASSIGNMENT_SUBMISSION.md  ✅ Main document
├── README.md                 ✅ Technical docs
├── backend/                  ✅ Python code
├── frontend/                 ✅ Next.js code
├── screenshots/              📸 Add these!
│   ├── 1-input-form.png
│   ├── 2-processing.png
│   ├── 3-video-player.png
│   ├── 4-frames-grid.png
│   └── 5-products-display.png
└── demo-video.mp4           🎥 Optional
```

---

## 🎯 SUCCESS CRITERIA

**Minimum for passing:**
✅ Application runs without crashes
✅ Can process at least 1 video
✅ Shows detected products
✅ Documentation is complete

**Excellent submission:**
✅ All of the above +
✅ Handles rate limits gracefully
✅ Clean, commented code
✅ Screenshots/demo video
✅ Performance optimizations documented
✅ Clear explanation of LangGraph workflow

---

## ⏰ TIME ESTIMATE

- Get servers running: **5 minutes**
- Test application: **10 minutes** (including 30-60s processing)
- Take screenshots: **10 minutes**
- Review documentation: **15 minutes**
- Package for submission: **10 minutes**

**Total: ~50 minutes to submission-ready**

---

## 💡 QUICK WINS

1. **Start the servers NOW** using `start-servers.bat`
2. **Run test_app.py** while servers are running
3. **Take screenshots** as soon as one job completes successfully
4. **Review ASSIGNMENT_SUBMISSION.md** - it's already complete!

Your application is **95% ready for submission**. Just need to:
- Get it running
- Test once successfully
- Capture evidence
- Submit!

Good luck! 🚀
