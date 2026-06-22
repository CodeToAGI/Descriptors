# CodeToAGI — Episode 43: Descriptors

**The hidden protocol behind @property, Django models, pydantic, and attrs — fully explained.**

## 📁 Files

- `manim_ep43.py` — Manim animation scenes
- `generate_ep43.py` — Full episode builder
- `positive_descriptor.py` — **Challenge solution**

## 🎯 Challenge

Build a **Positive** descriptor that:
1. Uses `__set_name__` for private storage
2. Validates values in `__set__`
3. Can be attached to multiple different classes
4. **Bonus**: Create a reusable `Typed` validator

**Solution included**: `positive_descriptor.py`

## 🛠️ Key Topics Covered

- The Descriptor Protocol (`__get__`, `__set__`, `__delete__`)
- Data vs Non-Data Descriptors
- `__set_name__` for private attribute storage
- How `@property` actually works under the hood
- Descriptor lookup order
- Real-world usage in Django, SQLAlchemy, pydantic, attrs

## Next Episode

**EP44 — Match/Case Pattern Matching**

---

Made with ❤️ for the CodeToAGI community
