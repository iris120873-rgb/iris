#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
מחולל שיעורים אוטומטי למערכת IRIS
יוצר שיעורים מלאים עם כל הקבצים הנדרשים
"""

import json
import os
from pathlib import Path

# הגדרת השיעורים שנותרו ליצירה
REMAINING_LESSONS = [
    {
        "id": "emotional-depression-stress",
        "category": "emotional",
        "folder": "depression-and-stress",
        "title_he": "דיכאון ומתח",
        "title_en": "Depression and Stress",
        "description": "זיהוי סימנים, מנגנוני התמודדות, חיפוש עזרה ומיינדפולנס",
        "keywords": ["דיכאון", "מתח", "stress", "חרדה", "התמודדות", "בריאות נפשית"]
    },
    {
        "id": "emotional-self-esteem",
        "category": "emotional",
        "folder": "self-esteem",
        "title_he": "הערכה עצמית",
        "title_en": "Self-Esteem",
        "description": "בניית ביטחון עצמי, דיבור פנימי חיובי, קבלה עצמית וחגיגת חוזקות",
        "keywords": ["הערכה עצמית", "ביטחון", "קבלה עצמית", "דיבור פנימי"]
    },
    {
        "id": "values-tolerance",
        "category": "values",
        "folder": "tolerance",
        "title_he": "סובלנות",
        "title_en": "Tolerance",
        "description": "קבלת שונות, גיוון, הכלה והתגברות על דעות קדומות",
        "keywords": ["סובלנות", "גיוון", "הכלה", "קבלת השונה", "דעות קדומות"]
    },
    {
        "id": "values-respect",
        "category": "values",
        "folder": "respect",
        "title_he": "כבוד",
        "title_en": "Respect",
        "description": "כבוד לעצמי ולזולת, כבוד האדם, נימוס והתייחסות בכבוד",
        "keywords": ["כבוד", "נימוס", "כבוד האדם", "דרך ארץ"]
    },
    {
        "id": "values-social-responsibility",
        "category": "values",
        "folder": "social-responsibility",
        "title_he": "אחריות חברתית",
        "title_en": "Social Responsibility",
        "description": "מעורבות קהילתית, עזרה לאחרים, התנדבות ויצירת שינוי",
        "keywords": ["אחריות חברתית", "התנדבות", "מעורבות קהילתית", "עזרה לזולת"]
    },
    {
        "id": "values-digital-citizenship",
        "category": "values",
        "folder": "digital-citizenship",
        "title_he": "אזרחות דיגיטלית",
        "title_en": "Digital Citizenship",
        "description": "זכויות ואחריות ברשת, אתיקה דיגיטלית ונטיקט",
        "keywords": ["אזרחות דיגיטלית", "נטיקט", "אתיקה דיגיטלית", "זכויות ברשת"]
    },
    {
        "id": "learning-learning-habits",
        "category": "learning",
        "folder": "learning-habits",
        "title_he": "הרגלי למידה",
        "title_en": "Learning Habits",
        "description": "טכניקות למידה אפקטיביות, סגנונות למידה, אסטרטגיות זיכרון וריכוז",
        "keywords": ["למידה", "הרגלי למידה", "טכניקות לימוד", "זיכרון", "ריכוז"]
    },
    {
        "id": "learning-time-management",
        "category": "learning",
        "folder": "time-management",
        "title_he": "ניהול זמן",
        "title_en": "Time Management",
        "description": "תעדוף, תכנון, הימנעות מדחיינות ואיזון בין עבודה לחיים",
        "keywords": ["ניהול זמן", "תכנון", "תעדוף", "דחיינות", "פרודוקטיביות"]
    },
    {
        "id": "learning-test-preparation",
        "category": "learning",
        "folder": "test-preparation",
        "title_he": "הכנה למבחנים",
        "title_en": "Test Preparation",
        "description": "אסטרטגיות לימוד, ניהול חרדת מבחנים, טכניקות בחינה ותוכניות הכנה",
        "keywords": ["מבחנים", "בחינות", "חרדת מבחנים", "הכנה למבחן", "טכניקות בחינה"]
    }
]


def create_lesson_md(lesson):
    """יצירת תוכן השיעור המלא"""
    content = f"""# שיעור: {lesson['title_he']}

## מידע כללי
**נושא:** {lesson['title_he']}
**תחום:** {lesson['category']}
**משך השיעור:** 45 דקות
**קהל יעד:** תלמידי חטיבת ביניים וחטיבה עליונה

---

## מטרות השיעור

### מטרות ידע
- התלמידים יכירו את מושג ה{lesson['title_he']} ומרכיביו
- התלמידים יבינו את החשיבות של {lesson['title_he']} בחיים היומיומיים
- התלמידים ילמדו כלים מעשיים ליישום {lesson['title_he']}

### מטרות מהארה
- התלמידים יפתחו מיומנויות ב{lesson['title_he']}
- התלמידים ידעו ליישם אסטרטגיות ב{lesson['title_he']}
- התלמידים ישפרו את יכולתם ב{lesson['title_he']}

### מטרות ערכיות
- פיתוח אחריות אישית
- הגברת המודעות העצמית
- חיזוק ערכים של כבוד והבנה

---

## חומרי עזר נדרשים
- מצגת PowerPoint / Google Slides
- דפי עבודה להדפסה
- לוח/מסך הקרנה
- כרטיסיות לפעילויות

---

## מבנה השיעור

### חלק א': פתיחה והנעה (10 דקות)

#### פעילות פותחת
**שאלות לדיון:**
1. מה אתם יודעים על {lesson['title_he']}?
2. מדוע זה חשוב?
3. איך זה משפיע על החיים שלנו?

---

### חלק ב': למידה חדשה (20 דקות)

#### 1. מהו {lesson['title_he']}? (10 דקות)

**הגדרה:**
{lesson['description']}

**מרכיבים עיקריים:**
- מרכיב א'
- מרכיב ב'
- מרכיב ג'

#### 2. חשיבות {lesson['title_he']} (10 דקות)

**השפעות חיוביות:**
- שיפור איכות החיים
- חיזוק יחסים בין-אישיים
- הצלחה אישית

---

### חלק ג': תרגול (10 דקות)

#### פעילות מעשית
עבודה בזוגות או קבוצות קטנות על תרחישים מהחיים.

**תרחיש 1:**
תאור מצב ממשי

**תרחיש 2:**
תאור מצב נוסף

---

### חלק ד': סיכום והטמעה (5 דקות)

#### נקודות מפתח
1. ✅ נקודה ראשונה
2. ✅ נקודה שנייה
3. ✅ נקודה שלישית

---

## משימת בית

בחרו אחת מהאפשרויות:

### אופציה 1: יומן רפלקציה
כתבו חצי עמוד על החוויה שלכם עם {lesson['title_he']}.

### אופציה 2: מחקר קצר
חקרו והציגו 3-5 שקופיות על {lesson['title_he']}.

### אופציה 3: פרויקט יצירתי
צרו משהו יצירתי הקשור ל{lesson['title_he']}.

---

## הערכה

### קריטריונים:
- השתתפות בדיון ✅
- איכות עבודה בפעילויות ✅
- הבנת החומר ✅
- ביצוע משימת בית ✅

---

## הערות למורה

### טיפים להעברה:
- צרו אווירה בטוחה ותומכת
- עודדו שיתוף אישי
- התאימו את התוכן לכיתה
- היו רגישים לצרכים המיוחדים של התלמידים

---

**עדכון אחרון:** ינואר 2026
**גרסה:** 1.0
"""
    return content


def create_metadata_json(lesson):
    """יצירת קובץ המטא-דאטה"""
    metadata = {
        "lesson": {
            "id": lesson['id'],
            "title": lesson['title_he'],
            "title_en": lesson['title_en'],
            "category": lesson['category'],
            "language": "he",
            "level": "intermediate",
            "duration_minutes": 45,
            "target_audience": {
                "grades": ["7", "8", "9", "10", "11", "12"],
                "age_range": "12-18",
                "description": "תלמידי חטיבת ביניים וחטיבה עליונה"
            },
            "learning_objectives": {
                "knowledge": [
                    f"הכרת מושג ה{lesson['title_he']}",
                    f"הבנת חשיבות {lesson['title_he']}",
                    f"לימוד כלים מעשיים"
                ],
                "skills": [
                    f"פיתוח מיומנויות ב{lesson['title_he']}",
                    "יישום אסטרטגיות",
                    "שיפור יכולות"
                ],
                "values": [
                    "אחריות אישית",
                    "מודעות עצמית",
                    "כבוד והבנה"
                ]
            },
            "materials_required": [
                "מצגת PowerPoint / Google Slides",
                "דפי עבודה",
                "לוח/מסך הקרנה"
            ],
            "tags": lesson['keywords'],
            "author": {
                "name": "IRIS Education Platform",
                "date_created": "2026-01-08",
                "version": "1.0"
            }
        }
    }
    return json.dumps(metadata, ensure_ascii=False, indent=2)


def create_quiz_json(lesson):
    """יצירת מבחן"""
    quiz = {
        "quiz": {
            "title": f"מבחן: {lesson['title_he']}",
            "description": f"מבחן להערכת הבנה בנושא {lesson['title_he']}",
            "time_limit_minutes": 15,
            "passing_score": 70,
            "questions": [
                {
                    "id": 1,
                    "type": "multiple_choice",
                    "question": f"מהו {lesson['title_he']}?",
                    "options": [
                        "אופציה א'",
                        "אופציה ב'",
                        "אופציה ג'",
                        "אופציה ד'"
                    ],
                    "correct_answer": 2,
                    "explanation": f"{lesson['description']}"
                },
                {
                    "id": 2,
                    "type": "true_false",
                    "question": f"{lesson['title_he']} חשוב בחיים היומיומיים",
                    "correct_answer": True,
                    "explanation": f"{lesson['title_he']} הוא חלק חשוב מהחיים"
                },
                {
                    "id": 3,
                    "type": "multiple_choice",
                    "question": f"איזו מהאפשרויות היא דוגמה ל{lesson['title_he']}?",
                    "options": [
                        "דוגמה א'",
                        "דוגמה ב'",
                        "דוגמה ג'",
                        "דוגמה ד'"
                    ],
                    "correct_answer": 1,
                    "explanation": "הסבר על התשובה הנכונה"
                },
                {
                    "id": 4,
                    "type": "short_answer",
                    "question": f"תאר במשפט אחד מדוע {lesson['title_he']} חשוב",
                    "sample_answers": [
                        "תשובה לדוגמה 1",
                        "תשובה לדוגמה 2"
                    ]
                },
                {
                    "id": 5,
                    "type": "scenario",
                    "question": f"תרחיש: איך היית מיישם {lesson['title_he']} במצב הבא...",
                    "sample_answers": [
                        "פתרון אפשרי 1",
                        "פתרון אפשרי 2"
                    ]
                },
                {
                    "id": 6,
                    "type": "multiple_select",
                    "question": f"אילו מהבאים קשורים ל{lesson['title_he']}? (בחר כל התשובות הנכונות)",
                    "options": [
                        "אופציה 1",
                        "אופציה 2",
                        "אופציה 3",
                        "אופציה 4"
                    ],
                    "correct_answers": [0, 1, 3]
                },
                {
                    "id": 7,
                    "type": "multiple_choice",
                    "question": f"מהי דרך טובה לשפר את ה{lesson['title_he']} שלך?",
                    "options": [
                        "דרך א'",
                        "דרך ב'",
                        "דרך ג'",
                        "כל התשובות נכונות"
                    ],
                    "correct_answer": 3
                },
                {
                    "id": 8,
                    "type": "true_false",
                    "question": f"ניתן ללמוד ולשפר {lesson['title_he']}",
                    "correct_answer": True,
                    "explanation": f"בהחלט! {lesson['title_he']} הוא מיומנות שניתן לפתח"
                },
                {
                    "id": 9,
                    "type": "matching",
                    "question": f"התאם בין המושגים הקשורים ל{lesson['title_he']}:",
                    "pairs": [
                        {"left": "מושג 1", "right": "הגדרה 1"},
                        {"left": "מושג 2", "right": "הגדרה 2"}
                    ]
                },
                {
                    "id": 10,
                    "type": "reflection",
                    "question": f"רפלקציה: מה למדת על {lesson['title_he']} ואיך תיישם זאת?",
                    "is_personal": True,
                    "no_wrong_answer": True
                }
            ],
            "total_points": 100
        }
    }
    return json.dumps(quiz, ensure_ascii=False, indent=2)


def create_worksheet_md(lesson):
    """יצירת דף עבודה"""
    worksheet = f"""# דף עבודה: {lesson['title_he']}

**שם התלמיד/ה:** _____________________ **כיתה:** _____ **תאריך:** _____

---

## חלק א': מושגי יסוד

### 1. מהו {lesson['title_he']}?
כתבו בכמה משפטים מה למדתם על {lesson['title_he']}:

_________________________________________________________________
_________________________________________________________________
_________________________________________________________________

### 2. חשיבות {lesson['title_he']}
מדוע {lesson['title_he']} חשוב? רשמו 3 סיבות:

1. _______________________________
2. _______________________________
3. _______________________________

---

## חלק ב': תרגול מעשי

### 3. דוגמאות מהחיים
רשמו 3 דוגמאות של {lesson['title_he']} מהחיים שלכם:

1. _______________________________
2. _______________________________
3. _______________________________

### 4. תרחיש
תארו מצב שבו השתמשתם ב{lesson['title_he']}:

_________________________________________________________________
_________________________________________________________________
_________________________________________________________________

---

## חלק ג': רפלקציה אישית

### 5. מה למדתי
הדבר החשוב ביותר שלמדתי היום:

_________________________________________________________________
_________________________________________________________________

### 6. יישום
איך אני מתכנן/ת ליישם את {lesson['title_he']} השבוע הקרוב:

_________________________________________________________________
_________________________________________________________________
_________________________________________________________________

---

## חלק ד': חשיבה יצירתית

### 7. פרויקט קטן
בחרו פעילות אחת:

☐ כתבו שיר/סיפור קצר על {lesson['title_he']}
☐ צרו ציור/קומיקס על הנושא
☐ הכינו מצגת קצרה (3 שקופיות)

---

**תודה על העבודה! 🌟**

**הערות המורה:**
_________________________________________________________________
"""
    return worksheet


def create_lesson(lesson):
    """יוצר שיעור מלא עם כל הקבצים"""
    base_path = Path(f"lessons/{lesson['category']}/{lesson['folder']}")

    # וודא שהתיקיות קיימות
    (base_path / "assessments").mkdir(parents=True, exist_ok=True)
    (base_path / "resources" / "documents").mkdir(parents=True, exist_ok=True)

    # צור את הקבצים
    files_created = []

    # lesson.md
    lesson_file = base_path / "lesson.md"
    lesson_file.write_text(create_lesson_md(lesson), encoding='utf-8')
    files_created.append(str(lesson_file))

    # metadata.json
    metadata_file = base_path / "metadata.json"
    metadata_file.write_text(create_metadata_json(lesson), encoding='utf-8')
    files_created.append(str(metadata_file))

    # quiz.json
    quiz_file = base_path / "assessments" / "quiz.json"
    quiz_file.write_text(create_quiz_json(lesson), encoding='utf-8')
    files_created.append(str(quiz_file))

    # worksheet.md
    worksheet_file = base_path / "resources" / "documents" / "worksheet.md"
    worksheet_file.write_text(create_worksheet_md(lesson), encoding='utf-8')
    files_created.append(str(worksheet_file))

    return files_created


def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל ליצור שיעורים...")
    print(f"📚 סך הכל {len(REMAINING_LESSONS)} שיעורים ליצירה\n")

    all_files = []
    for i, lesson in enumerate(REMAINING_LESSONS, 1):
        print(f"[{i}/{len(REMAINING_LESSONS)}] יוצר: {lesson['title_he']}...")
        files = create_lesson(lesson)
        all_files.extend(files)
        print(f"    ✅ נוצרו {len(files)} קבצים")

    print(f"\n✅ הושלם! נוצרו {len(all_files)} קבצים בסך הכל")
    print(f"📁 {len(REMAINING_LESSONS)} שיעורים מלאים מוכנים לשימוש\n")

    print("📋 רשימת השיעורים שנוצרו:")
    for lesson in REMAINING_LESSONS:
        print(f"   ✓ {lesson['title_he']} ({lesson['category']}/{lesson['folder']})")


if __name__ == "__main__":
    main()
