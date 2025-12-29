#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
برنامج شفرة مورس الشامل - الإصدار المحسّن
Comprehensive Morse Code Application - Enhanced Version
يدعم اللغتين العربية والإنجليزية مع واجهة رسومية متقدمة
"""

import sys
import json
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QTextEdit, QPushButton, QLabel, 
                             QTabWidget, QTableWidget, QTableWidgetItem, 
                             QMessageBox, QFrame, QSplitter, QFileDialog,
                             QLineEdit, QComboBox, QCheckBox, QSlider,
                             QGroupBox, QProgressBar)
from PyQt5.QtCore import Qt, QTimer, QPropertyAnimation, QEasingCurve, pyqtSignal
from PyQt5.QtGui import QFont, QIcon, QPalette, QColor, QTextCharFormat, QTextCursor
from PyQt5.QtMultimedia import QSound
import time


class MorseCodeConverter:
    """
    فئة تحويل شفرة مورس المحسّنة
    تحتوي على قواميس التحويل والوظائف الأساسية
    """
    
    # قاموس الحروف الإنجليزية
    ENGLISH_TO_MORSE = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.', 
        'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
        'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
        'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
        'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
        'Z': '--..', '0': '-----', '1': '.----', '2': '..---', 
        '3': '...--', '4': '....-', '5': '.....', '6': '-....',
        '7': '--...', '8': '---..', '9': '----.', ' ': '/'
    }
    
    # قاموس الحروف العربية
    ARABIC_TO_MORSE = {
        'ا': '.-', 'أ': '.-', 'إ': '.-', 'آ': '.-', 'ب': '-...', 
        'ت': '-', 'ث': '-.-.', 'ج': '.---', 'ح': '....', 'خ': '---',
        'د': '-..', 'ذ': '--..', 'ر': '.-.', 'ز': '---.',
        'س': '...', 'ش': '----', 'ص': '-..-', 'ض': '...-',
        'ط': '..-', 'ظ': '-.--', 'ع': '.-.-', 'غ': '--.',
        'ف': '..-.', 'ق': '--.-', 'ك': '-.-', 'ل': '.-..',
        'م': '--', 'ن': '-.', 'ه': '..-..', 'و': '.--',
        'ي': '..', 'ى': '..', 'ة': '.-.-', 'ء': '.', ' ': '/'
    }
    
    # علامات الترقيم المشتركة
    PUNCTUATION_TO_MORSE = {
        '.': '.-.-.-', ',': '--..--', '?': '..--..', "'": '.----.',
        '!': '-.-.--', '/': '-..-.', '(': '-.--.', ')': '-.--.-',
        '&': '.-...', ':': '---...', ';': '-.-.-.', '=': '-...-',
        '+': '.-.-.', '-': '-....-', '_': '..--.-', '"': '.-..-.',
        '$': '...-..-', '@': '.--.-.'
    }
    
    def __init__(self):
        """تهيئة المحول وإنشاء القواميس العكسية"""
        # دمج جميع القواميس
        self.to_morse = {**self.ENGLISH_TO_MORSE, **self.ARABIC_TO_MORSE, 
                        **self.PUNCTUATION_TO_MORSE}
        
        # إنشاء قواميس عكسية منفصلة
        self.from_morse_english = {v: k for k, v in self.ENGLISH_TO_MORSE.items()}
        self.from_morse_arabic = {v: k for k, v in self.ARABIC_TO_MORSE.items()}
        self.from_morse_punct = {v: k for k, v in self.PUNCTUATION_TO_MORSE.items()}
    
    def text_to_morse(self, text):
        """
        تحويل النص إلى شفرة مورس
        :param text: النص المراد تحويله
        :return: شفرة مورس
        """
        text = text.upper()
        morse_code = []
        
        for char in text:
            if char in self.to_morse:
                morse_code.append(self.to_morse[char])
            else:
                morse_code.append('?')  # رمز غير معروف
        
        return ' '.join(morse_code)
    
    def morse_to_text(self, morse, prefer_arabic=False):
        """
        تحويل شفرة مورس إلى نص
        :param morse: شفرة مورس
        :param prefer_arabic: إذا كان True، يفضل الحروف العربية
        :return: النص المحول
        """
        words = morse.split(' / ')  # فصل الكلمات
        decoded_words = []
        
        for word in words:
            chars = word.split(' ')  # فصل الأحرف
            decoded_chars = []
            
            for char in chars:
                if not char:
                    continue
                    
                decoded_char = None
                
                # البحث في علامات الترقيم أولاً
                if char in self.from_morse_punct:
                    decoded_char = self.from_morse_punct[char]
                # إذا كان يفضل العربية
                elif prefer_arabic and char in self.from_morse_arabic:
                    decoded_char = self.from_morse_arabic[char]
                # البحث في الإنجليزية
                elif char in self.from_morse_english:
                    decoded_char = self.from_morse_english[char]
                # البحث في العربية كخيار أخير
                elif char in self.from_morse_arabic:
                    decoded_char = self.from_morse_arabic[char]
                else:
                    decoded_char = '?'
                
                decoded_chars.append(decoded_char)
            
            decoded_words.append(''.join(decoded_chars))
        
        return ' '.join(decoded_words)
    
    def get_all_codes(self):
        """
        الحصول على جميع الرموز مرتبة
        :return: قائمة بالأحرف ورموزها
        """
        codes = []
        
        # الحروف الإنجليزية
        for char in sorted(self.ENGLISH_TO_MORSE.keys()):
            if char != ' ':
                codes.append(('English', char, self.ENGLISH_TO_MORSE[char]))
        
        # الحروف العربية
        for char in sorted(self.ARABIC_TO_MORSE.keys()):
            if char != ' ':
                codes.append(('العربية', char, self.ARABIC_TO_MORSE[char]))
        
        # علامات الترقيم
        for char in sorted(self.PUNCTUATION_TO_MORSE.keys()):
            codes.append(('Punctuation', char, self.PUNCTUATION_TO_MORSE[char]))
        
        return codes
    
    def validate_morse(self, morse):
        """
        التحقق من صحة شفرة مورس
        :param morse: شفرة مورس للتحقق
        :return: True إذا كانت صحيحة
        """
        allowed_chars = {'.', '-', ' ', '/'}
        return all(c in allowed_chars for c in morse)


class MorseCodeGUI(QMainWindow):
    """
    الواجهة الرسومية الرئيسية للبرنامج - النسخة المحسّنة
    """
    
    def __init__(self):
        super().__init__()
        self.converter = MorseCodeConverter()
        self.init_ui()
        self.init_stats()
    
    def init_stats(self):
        """تهيئة الإحصائيات"""
        self.stats = {
            'encoded_chars': 0,
            'decoded_chars': 0,
            'total_conversions': 0
        }
    
    def init_ui(self):
        """تهيئة الواجهة الرسومية"""
        self.setWindowTitle('برنامج شفرة مورس الشامل المحسّن | Enhanced Morse Code Converter')
        self.setGeometry(100, 100, 1200, 800)
        self.setStyleSheet(self.get_stylesheet())
        
        # إنشاء الويدجت الرئيسي
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        
        # التخطيط الرئيسي
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)
        
        # العنوان
        title = QLabel('🔊 برنامج شفرة مورس الشامل المحسّن')
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont('Arial', 22, QFont.Bold))
        title.setStyleSheet('color: #2c3e50; padding: 15px; background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #3498db, stop:1 #2ecc71);')
        main_layout.addWidget(title)
        
        # شريط الإحصائيات
        stats_bar = self.create_stats_bar()
        main_layout.addWidget(stats_bar)
        
        # إنشاء التبويبات
        self.tabs = QTabWidget()
        self.tabs.setFont(QFont('Arial', 11))
        main_layout.addWidget(self.tabs)
        
        # إضافة التبويبات
        self.create_encoder_tab()
        self.create_decoder_tab()
        self.create_learning_tab()
        self.create_practice_tab()
        self.create_tools_tab()
        
        # شريط الحالة
        self.statusBar().showMessage('جاهز | Ready')
        self.statusBar().setStyleSheet('background-color: #ecf0f1; padding: 5px;')
    
    def create_stats_bar(self):
        """إنشاء شريط الإحصائيات"""
        stats_frame = QFrame()
        stats_frame.setFrameShape(QFrame.StyledPanel)
        stats_layout = QHBoxLayout()
        stats_frame.setLayout(stats_layout)
        
        self.stats_label = QLabel('📊 الإحصائيات: 0 تحويلات | 0 أحرف مشفرة | 0 أحرف مفكوكة')
        self.stats_label.setFont(QFont('Arial', 10))
        self.stats_label.setStyleSheet('color: #34495e; padding: 5px;')
        stats_layout.addWidget(self.stats_label)
        
        return stats_frame
    
    def update_stats(self, encoded=0, decoded=0):
        """تحديث الإحصائيات"""
        self.stats['encoded_chars'] += encoded
        self.stats['decoded_chars'] += decoded
        if encoded > 0 or decoded > 0:
            self.stats['total_conversions'] += 1
        
        self.stats_label.setText(
            f"📊 الإحصائيات: {self.stats['total_conversions']} تحويلات | "
            f"{self.stats['encoded_chars']} أحرف مشفرة | "
            f"{self.stats['decoded_chars']} أحرف مفكوكة"
        )
    
    def create_encoder_tab(self):
        """إنشاء تبويب التشفير المحسّن"""
        encoder_widget = QWidget()
        layout = QVBoxLayout()
        encoder_widget.setLayout(layout)
        
        # تعليمات
        instructions = QLabel('📝 أدخل النص بالعربية أو الإنجليزية للتحويل إلى شفرة مورس:')
        instructions.setFont(QFont('Arial', 11))
        instructions.setStyleSheet('color: #34495e; padding: 10px;')
        layout.addWidget(instructions)
        
        # حقل إدخال النص
        self.input_text = QTextEdit()
        self.input_text.setPlaceholderText('اكتب النص هنا...\nWrite text here...\n\nيدعم: الأحرف العربية والإنجليزية والأرقام وعلامات الترقيم')
        self.input_text.setFont(QFont('Arial', 12))
        self.input_text.setMinimumHeight(150)
        self.input_text.textChanged.connect(self.on_text_changed)
        layout.addWidget(self.input_text)
        
        # عداد الأحرف
        self.char_count_label = QLabel('عدد الأحرف: 0')
        self.char_count_label.setFont(QFont('Arial', 9))
        self.char_count_label.setStyleSheet('color: #7f8c8d;')
        layout.addWidget(self.char_count_label)
        
        # أزرار التحكم
        buttons_layout = QHBoxLayout()
        
        encode_btn = QPushButton('🔐 تحويل إلى مورس | Encode to Morse')
        encode_btn.setFont(QFont('Arial', 11, QFont.Bold))
        encode_btn.clicked.connect(self.encode_text)
        encode_btn.setMinimumHeight(45)
        buttons_layout.addWidget(encode_btn)
        
        clear_btn = QPushButton('🗑️ مسح | Clear')
        clear_btn.setFont(QFont('Arial', 11))
        clear_btn.clicked.connect(lambda: self.clear_fields(self.input_text, self.output_morse))
        clear_btn.setMinimumHeight(45)
        buttons_layout.addWidget(clear_btn)
        
        save_btn = QPushButton('💾 حفظ | Save')
        save_btn.setFont(QFont('Arial', 11))
        save_btn.clicked.connect(lambda: self.save_to_file(self.output_morse.toPlainText(), 'morse'))
        save_btn.setMinimumHeight(45)
        buttons_layout.addWidget(save_btn)
        
        layout.addLayout(buttons_layout)
        
        # عنوان النتيجة
        result_label = QLabel('📤 شفرة مورس | Morse Code Output:')
        result_label.setFont(QFont('Arial', 11))
        result_label.setStyleSheet('color: #34495e; padding: 10px;')
        layout.addWidget(result_label)
        
        # حقل عرض شفرة مورس
        self.output_morse = QTextEdit()
        self.output_morse.setReadOnly(True)
        self.output_morse.setFont(QFont('Courier New', 14))
        self.output_morse.setMinimumHeight(150)
        self.output_morse.setStyleSheet('background-color: #ecf0f1; color: #2c3e50;')
        layout.addWidget(self.output_morse)
        
        # أزرار إضافية
        extra_buttons = QHBoxLayout()
        
        copy_btn = QPushButton('📋 نسخ النتيجة | Copy Result')
        copy_btn.setFont(QFont('Arial', 11))
        copy_btn.clicked.connect(lambda: self.copy_to_clipboard(self.output_morse))
        copy_btn.setMinimumHeight(40)
        extra_buttons.addWidget(copy_btn)
        
        reverse_btn = QPushButton('🔄 عكس التحويل | Reverse')
        reverse_btn.setFont(QFont('Arial', 11))
        reverse_btn.clicked.connect(self.reverse_to_decoder)
        reverse_btn.setMinimumHeight(40)
        extra_buttons.addWidget(reverse_btn)
        
        layout.addLayout(extra_buttons)
        
        self.tabs.addTab(encoder_widget, '🔐 التشفير | Encode')
    
    def create_decoder_tab(self):
        """إنشاء تبويب فك التشفير المحسّن"""
        decoder_widget = QWidget()
        layout = QVBoxLayout()
        decoder_widget.setLayout(layout)
        
        # تعليمات
        instructions = QLabel('🔓 أدخل شفرة مورس لفك تشفيرها (استخدم / للفصل بين الكلمات):')
        instructions.setFont(QFont('Arial', 11))
        instructions.setStyleSheet('color: #34495e; padding: 10px;')
        layout.addWidget(instructions)
        
        # خيارات فك التشفير
        options_group = QGroupBox('خيارات فك التشفير | Decoding Options')
        options_layout = QHBoxLayout()
        options_group.setLayout(options_layout)
        
        self.lang_combo = QComboBox()
        self.lang_combo.addItems(['عربي | Arabic', 'إنجليزي | English'])
        self.lang_combo.setFont(QFont('Arial', 10))
        options_layout.addWidget(QLabel('اللغة المفضلة:'))
        options_layout.addWidget(self.lang_combo)
        
        self.auto_validate = QCheckBox('التحقق التلقائي | Auto Validate')
        self.auto_validate.setChecked(True)
        options_layout.addWidget(self.auto_validate)
        
        layout.addWidget(options_group)
        
        # حقل إدخال مورس
        self.input_morse = QTextEdit()
        self.input_morse.setPlaceholderText('أدخل شفرة مورس هنا...\nمثال: -- .-. -.-. -... . / .... . .-.. .-.. ---')
        self.input_morse.setFont(QFont('Courier New', 12))
        self.input_morse.setMinimumHeight(150)
        layout.addWidget(self.input_morse)
        
        # أزرار التحكم
        buttons_layout = QHBoxLayout()
        
        decode_btn_ar = QPushButton('🔓 فك التشفير (عربي) | Decode (Arabic)')
        decode_btn_ar.setFont(QFont('Arial', 11, QFont.Bold))
        decode_btn_ar.clicked.connect(lambda: self.decode_morse(prefer_arabic=True))
        decode_btn_ar.setMinimumHeight(45)
        decode_btn_ar.setStyleSheet('QPushButton { background-color: #27ae60; } QPushButton:hover { background-color: #229954; }')
        buttons_layout.addWidget(decode_btn_ar)
        
        decode_btn_en = QPushButton('🔓 فك التشفير (إنجليزي) | Decode (English)')
        decode_btn_en.setFont(QFont('Arial', 11, QFont.Bold))
        decode_btn_en.clicked.connect(lambda: self.decode_morse(prefer_arabic=False))
        decode_btn_en.setMinimumHeight(45)
        decode_btn_en.setStyleSheet('QPushButton { background-color: #2980b9; }')
        buttons_layout.addWidget(decode_btn_en)
        
        clear_btn = QPushButton('🗑️ مسح | Clear')
        clear_btn.setFont(QFont('Arial', 11))
        clear_btn.clicked.connect(lambda: self.clear_fields(self.input_morse, self.output_text))
        clear_btn.setMinimumHeight(45)
        buttons_layout.addWidget(clear_btn)
        
        layout.addLayout(buttons_layout)
        
        # عنوان النتيجة
        result_label = QLabel('📥 النص المفكوك | Decoded Text:')
        result_label.setFont(QFont('Arial', 11))
        result_label.setStyleSheet('color: #34495e; padding: 10px;')
        layout.addWidget(result_label)
        
        # حقل عرض النص
        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setFont(QFont('Arial', 14))
        self.output_text.setMinimumHeight(150)
        self.output_text.setStyleSheet('background-color: #ecf0f1;')
        layout.addWidget(self.output_text)
        
        # أزرار إضافية
        extra_buttons = QHBoxLayout()
        
        copy_btn = QPushButton('📋 نسخ النتيجة | Copy Result')
        copy_btn.setFont(QFont('Arial', 11))
        copy_btn.clicked.connect(lambda: self.copy_to_clipboard(self.output_text))
        copy_btn.setMinimumHeight(40)
        extra_buttons.addWidget(copy_btn)
        
        save_btn = QPushButton('💾 حفظ | Save')
        save_btn.setFont(QFont('Arial', 11))
        save_btn.clicked.connect(lambda: self.save_to_file(self.output_text.toPlainText(), 'text'))
        save_btn.setMinimumHeight(40)
        extra_buttons.addWidget(save_btn)
        
        layout.addLayout(extra_buttons)
        
        self.tabs.addTab(decoder_widget, '🔓 فك التشفير | Decode')
    
    def create_learning_tab(self):
        """إنشاء تبويب التعلم المحسّن"""
        learning_widget = QWidget()
        layout = QVBoxLayout()
        learning_widget.setLayout(layout)
        
        # عنوان
        title = QLabel('📚 تعلم شفرة مورس | Learn Morse Code')
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont('Arial', 16, QFont.Bold))
        title.setStyleSheet('color: #2c3e50; padding: 10px;')
        layout.addWidget(title)
        
        # معلومات إضافية
        info_frame = QFrame()
        info_frame.setFrameShape(QFrame.StyledPanel)
        info_layout = QVBoxLayout()
        info_frame.setLayout(info_layout)
        
        info_title = QLabel('📖 معلومات أساسية | Basic Information')
        info_title.setFont(QFont('Arial', 12, QFont.Bold))
        info_layout.addWidget(info_title)
        
        info_text = QLabel(
            '• النقطة (.) تمثل إشارة قصيرة - Dit\n'
            '• الشرطة (-) تمثل إشارة طويلة - Dah\n'
            '• المسافة بين الأحرف: مسافة واحدة\n'
            '• المسافة بين الكلمات: إشارة الشرطة المائلة (/)\n'
            '• طول الشرطة = 3 أضعاف طول النقطة'
        )
        info_text.setFont(QFont('Arial', 10))
        info_text.setStyleSheet('color: #34495e; padding: 10px;')
        info_layout.addWidget(info_text)
        
        layout.addWidget(info_frame)
        
        # شريط البحث
        search_layout = QHBoxLayout()
        search_label = QLabel('🔍 بحث:')
        search_label.setFont(QFont('Arial', 10))
        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText('ابحث عن حرف أو رمز...')
        self.search_box.setFont(QFont('Arial', 10))
        self.search_box.textChanged.connect(self.filter_morse_table)
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_box)
        layout.addLayout(search_layout)
        
        # جدول الرموز
        self.morse_table = QTableWidget()
        self.morse_table.setColumnCount(3)
        self.morse_table.setHorizontalHeaderLabels(['اللغة | Language', 'الحرف | Character', 'شفرة مورس | Morse Code'])
        self.morse_table.horizontalHeader().setFont(QFont('Arial', 11, QFont.Bold))
        self.morse_table.setFont(QFont('Arial', 11))
        self.morse_table.setAlternatingRowColors(True)
        self.morse_table.setSelectionBehavior(QTableWidget.SelectRows)
        
        # ملء الجدول
        self.all_codes = self.converter.get_all_codes()
        self.populate_morse_table(self.all_codes)
        
        layout.addWidget(self.morse_table)
        
        # زر تصدير
        export_btn = QPushButton('📤 تصدير الجدول | Export Table')
        export_btn.setFont(QFont('Arial', 11))
        export_btn.clicked.connect(self.export_morse_table)
        export_btn.setMinimumHeight(40)
        layout.addWidget(export_btn)
        
        self.tabs.addTab(learning_widget, '📚 التعلم | Learn')
    
    def create_practice_tab(self):
        """إنشاء تبويب التدريب"""
        practice_widget = QWidget()
        layout = QVBoxLayout()
        practice_widget.setLayout(layout)
        
        title = QLabel('🎯 تدرب على شفرة مورس | Practice Morse Code')
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont('Arial', 16, QFont.Bold))
        title.setStyleSheet('color: #2c3e50; padding: 10px;')
        layout.addWidget(title)
        
        # قسم الاختبار السريع
        quiz_group = QGroupBox('⚡ اختبار سريع | Quick Quiz')
        quiz_layout = QVBoxLayout()
        quiz_group.setLayout(quiz_layout)
        
        self.quiz_question = QLabel('اضغط على "سؤال جديد" للبدء')
        self.quiz_question.setFont(QFont('Arial', 14, QFont.Bold))
        self.quiz_question.setAlignment(Qt.AlignCenter)
        self.quiz_question.setStyleSheet('padding: 20px; background-color: #ecf0f1; border-radius: 10px;')
        quiz_layout.addWidget(self.quiz_question)
        
        self.quiz_answer = QLineEdit()
        self.quiz_answer.setPlaceholderText('اكتب إجابتك هنا...')
        self.quiz_answer.setFont(QFont('Arial', 12))
        self.quiz_answer.setMinimumHeight(40)
        quiz_layout.addWidget(self.quiz_answer)
        
        quiz_buttons = QHBoxLayout()
        
        new_quiz_btn = QPushButton('🎲 سؤال جديد | New Question')
        new_quiz_btn.setFont(QFont('Arial', 11))
        new_quiz_btn.clicked.connect(self.generate_quiz)
        new_quiz_btn.setMinimumHeight(40)
        quiz_buttons.addWidget(new_quiz_btn)
        
        check_btn = QPushButton('✓ تحقق | Check Answer')
        check_btn.setFont(QFont('Arial', 11))
        check_btn.clicked.connect(self.check_quiz_answer)
        check_btn.setMinimumHeight(40)
        quiz_buttons.addWidget(check_btn)
        
        quiz_layout.addLayout(quiz_buttons)
        
        self.quiz_result = QLabel('')
        self.quiz_result.setFont(QFont('Arial', 12))
        self.quiz_result.setAlignment(Qt.AlignCenter)
        quiz_layout.addWidget(self.quiz_result)
        
        layout.addWidget(quiz_group)
        
        # نصائح التعلم
        tips_group = QGroupBox('💡 نصائح التعلم | Learning Tips')
        tips_layout = QVBoxLayout()
        tips_group.setLayout(tips_layout)
        
        tips_text = QLabel(
            '1️⃣ ابدأ بالحروف الشائعة مثل E (.) و T (-)\n'
            '2️⃣ تدرب يومياً لمدة 10-15 دقيقة\n'
            '3️⃣ استخدم الإيقاع لحفظ الرموز\n'
            '4️⃣ مارس مع صديق لتحسين السرعة\n'
            '5️⃣ استمع إلى تسجيلات شفرة مورس'
        )
        tips_text.setFont(QFont('Arial', 10))
        tips_text.setStyleSheet('padding: 10px;')
        tips_layout.addWidget(tips_text)
        
        layout.addWidget(tips_group)
        layout.addStretch()
        
        self.tabs.addTab(practice_widget, '🎯 التدريب | Practice')
    
    def create_tools_tab(self):
        """إنشاء تبويب الأدوات"""
        tools_widget = QWidget()
        layout = QVBoxLayout()
        tools_widget.setLayout(layout)
        
        title = QLabel('🛠️ أدوات إضافية | Additional Tools')
        title.setAlignment(Qt.AlignCenter)
        title.setFont(QFont('Arial', 16, QFont.Bold))
        title.setStyleSheet('color: #2c3e50; padding: 10px;')
        layout.addWidget(title)
        
        # أداة تحليل النص
        analysis_group = QGroupBox('📊 تحليل النص | Text Analysis')
        analysis_layout = QVBoxLayout()
        analysis_group.setLayout(analysis_layout)
        
        self.analysis_input = QTextEdit()
        self.analysis_input.setPlaceholderText('أدخل نصاً للتحليل...')
        self.analysis_input.setFont(QFont('Arial', 11))
        self.analysis_input.setMaximumHeight(100)
        analysis_layout.addWidget(self.analysis_input)
        
        analyze_btn = QPushButton('🔍 تحليل | Analyze')
        analyze_btn.setFont(QFont('Arial', 11))
        analyze_btn.clicked.connect(self.analyze_text)
        analyze_btn.setMinimumHeight(40)
        analysis_layout.addWidget(analyze_btn)
        
        self.analysis_result = QLabel('النتيجة ستظهر هنا...')
        self.analysis_result.setFont(QFont('Arial', 10))
        self.analysis_result.setStyleSheet('padding: 10px; background-color: #ecf0f1; border-radius: 5px;')
        self.analysis_result.setWordWrap(True)
        analysis_layout.addWidget(self.analysis_result)
        
        layout.addWidget(analysis_group)
        
        # أداة المقارنة
        compare_group = QGroupBox('⚖️ مقارنة النصوص | Compare Texts')
        compare_layout = QVBoxLayout()
        compare_group.setLayout(compare_layout)
        
        compare_h_layout = QHBoxLayout()
        
        compare_v1 = QVBoxLayout()
        compare_v1.addWidget(QLabel('النص الأول:'))
        self.compare_text1 = QTextEdit()
        self.compare_text1.setMaximumHeight(80)
        compare_v1.addWidget(self.compare_text1)
        
        compare_v2 = QVBoxLayout()
        compare_v2.addWidget(QLabel('النص الثاني:'))
        self.compare_text2 = QTextEdit()
        self.compare_text2.setMaximumHeight(80)
        compare_v2.addWidget(self.compare_text2)
        
        compare_h_layout.addLayout(compare_v1)
        compare_h_layout.addLayout(compare_v2)
        compare_layout.addLayout(compare_h_layout)
        
        compare_btn = QPushButton('🔄 مقارنة | Compare')
        compare_btn.setFont(QFont('Arial', 11))
        compare_btn.clicked.connect(self.compare_texts)
        compare_btn.setMinimumHeight(40)
        compare_layout.addWidget(compare_btn)
        
        self.compare_result = QLabel('النتيجة ستظهر هنا...')
        self.compare_result.setFont(QFont('Arial', 10))
        self.compare_result.setStyleSheet('padding: 10px; background-color: #ecf0f1; border-radius: 5px;')
        self.compare_result.setWordWrap(True)
        compare_layout.addWidget(self.compare_result)
        
        layout.addWidget(compare_group)
        layout.addStretch()
        
        self.tabs.addTab(tools_widget, '🛠️ الأدوات | Tools')
    
    def on_text_changed(self):
        """تحديث عداد الأحرف"""
        text = self.input_text.toPlainText()
        self.char_count_label.setText(f'عدد الأحرف: {len(text)}')
    
    def populate_morse_table(self, codes):
        """ملء جدول مورس"""
        self.morse_table.setRowCount(len(codes))
        
        for i, (lang, char, morse) in enumerate(codes):
            self.morse_table.setItem(i, 0, QTableWidgetItem(lang))
            self.morse_table.setItem(i, 1, QTableWidgetItem(char))
            morse_item = QTableWidgetItem(morse)
            morse_item.setFont(QFont('Courier New', 12, QFont.Bold))
            self.morse_table.setItem(i, 2, morse_item)
        
        self.morse_table.resizeColumnsToContents()
    
    def filter_morse_table(self):
        """تصفية جدول مورس"""
        search_text = self.search_box.text().upper()
        
        if not search_text:
            self.populate_morse_table(self.all_codes)
            return
        
        filtered_codes = [
            (lang, char, morse) for lang, char, morse in self.all_codes
            if search_text in char.upper() or search_text in morse
        ]
        
        self.populate_morse_table(filtered_codes)
    
    def encode_text(self):
        """تحويل النص إلى شفرة مورس"""
        text = self.input_text.toPlainText().strip()
        
        if not text:
            QMessageBox.warning(self, 'تحذير | Warning', 
                              'الرجاء إدخال نص للتحويل!\nPlease enter text to encode!')
            return
        
        morse_code = self.converter.text_to_morse(text)
        self.output_morse.setPlainText(morse_code)
        self.update_stats(encoded=len(text))
        self.statusBar().showMessage(f'✓ تم التشفير بنجاح | Encoded successfully', 3000)
    
    def decode_morse(self, prefer_arabic=False):
        """فك تشفير شفرة مورس"""
        morse = self.input_morse.toPlainText().strip()
        
        if not morse:
            QMessageBox.warning(self, 'تحذير | Warning', 
                              'الرجاء إدخال شفرة مورس لفك تشفيرها!\nPlease enter morse code to decode!')
            return
        
        # التحقق من صحة شفرة مورس
        if self.auto_validate.isChecked():
            if not self.converter.validate_morse(morse):
                QMessageBox.warning(self, 'تحذير | Warning',
                                  'شفرة مورس غير صحيحة! استخدم فقط: . - / والمسافات\n'
                                  'Invalid morse code! Use only: . - / and spaces')
                return
        
        decoded_text = self.converter.morse_to_text(morse, prefer_arabic)
        self.output_text.setPlainText(decoded_text)
        self.update_stats(decoded=len(decoded_text))
        self.statusBar().showMessage(f'✓ تم فك التشفير بنجاح | Decoded successfully', 3000)
    
    def clear_fields(self, input_field, output_field):
        """مسح الحقول"""
        input_field.clear()
        output_field.clear()
        self.statusBar().showMessage('تم المسح | Cleared', 2000)
    
    def copy_to_clipboard(self, text_edit):
        """نسخ النص إلى الحافظة"""
        text = text_edit.toPlainText()
        
        if not text:
            QMessageBox.information(self, 'معلومة | Info', 
                                  'لا يوجد نص للنسخ!\nNo text to copy!')
            return
        
        clipboard = QApplication.clipboard()
        clipboard.setText(text)
        self.statusBar().showMessage('✓ تم النسخ | Copied', 2000)
    
    def save_to_file(self, content, file_type):
        """حفظ المحتوى إلى ملف"""
        if not content:
            QMessageBox.warning(self, 'تحذير | Warning',
                              'لا يوجد محتوى للحفظ!\nNo content to save!')
            return
        
        file_filter = 'Text Files (*.txt);;All Files (*.*)'
        filename, _ = QFileDialog.getSaveFileName(self, 'حفظ الملف | Save File',
                                                 f'morse_{file_type}.txt',
                                                 file_filter)
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(content)
                self.statusBar().showMessage(f'✓ تم الحفظ في {filename} | Saved successfully', 3000)
            except Exception as e:
                QMessageBox.critical(self, 'خطأ | Error',
                                   f'فشل الحفظ: {str(e)}\nSave failed!')
    
    def reverse_to_decoder(self):
        """نقل النتيجة إلى تبويب فك التشفير"""
        morse = self.output_morse.toPlainText()
        if morse:
            self.input_morse.setPlainText(morse)
            self.tabs.setCurrentIndex(1)
            self.statusBar().showMessage('تم النقل إلى فك التشفير | Moved to decoder', 2000)
    
    def export_morse_table(self):
        """تصدير جدول مورس"""
        filename, _ = QFileDialog.getSaveFileName(self, 'تصدير الجدول | Export Table',
                                                 'morse_table.txt',
                                                 'Text Files (*.txt);;CSV Files (*.csv)')
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write('اللغة\tالحرف\tشفرة مورس\n')
                    f.write('='*50 + '\n')
                    for lang, char, morse in self.all_codes:
                        f.write(f'{lang}\t{char}\t{morse}\n')
                self.statusBar().showMessage('✓ تم التصدير | Exported successfully', 3000)
            except Exception as e:
                QMessageBox.critical(self, 'خطأ | Error', f'فشل التصدير: {str(e)}')
    
    def generate_quiz(self):
        """توليد سؤال اختبار"""
        import random
        
        codes = self.converter.get_all_codes()
        lang, char, morse = random.choice(codes)
        
        if random.choice([True, False]):
            self.quiz_question.setText(f'ما هي شفرة مورس للحرف: {char} ؟')
            self.current_quiz_answer = morse
        else:
            self.quiz_question.setText(f'ما هو الحرف الممثل بالرمز: {morse} ؟')
            self.current_quiz_answer = char
        
        self.quiz_answer.clear()
        self.quiz_result.clear()
    
    def check_quiz_answer(self):
        """التحقق من إجابة الاختبار"""
        user_answer = self.quiz_answer.text().strip().upper()
        correct_answer = self.current_quiz_answer.upper() if hasattr(self, 'current_quiz_answer') else ''
        
        if not user_answer:
            QMessageBox.warning(self, 'تحذير', 'الرجاء إدخال إجابة!')
            return
        
        if user_answer == correct_answer:
            self.quiz_result.setText('✅ إجابة صحيحة! | Correct!')
            self.quiz_result.setStyleSheet('color: green; font-weight: bold;')
        else:
            self.quiz_result.setText(f'❌ خطأ! الإجابة الصحيحة: {correct_answer}')
            self.quiz_result.setStyleSheet('color: red; font-weight: bold;')
    
    def analyze_text(self):
        """تحليل النص"""
        text = self.analysis_input.toPlainText().strip()
        
        if not text:
            return
        
        char_count = len(text)
        word_count = len(text.split())
        arabic_count = sum(1 for c in text if '\u0600' <= c <= '\u06FF')
        english_count = sum(1 for c in text if c.isalpha() and c.isascii())
        digit_count = sum(1 for c in text if c.isdigit())
        space_count = text.count(' ')
        
        morse = self.converter.text_to_morse(text)
        morse_length = len(morse)
        
        result = f"""
📊 نتائج التحليل:
• عدد الأحرف: {char_count}
• عدد الكلمات: {word_count}
• أحرف عربية: {arabic_count}
• أحرف إنجليزية: {english_count}
• أرقام: {digit_count}
• مسافات: {space_count}
• طول شفرة مورس: {morse_length} حرف
        """
        
        self.analysis_result.setText(result.strip())
    
    def compare_texts(self):
        """مقارنة نصين"""
        text1 = self.compare_text1.toPlainText().strip()
        text2 = self.compare_text2.toPlainText().strip()
        
        if not text1 or not text2:
            QMessageBox.warning(self, 'تحذير', 'الرجاء إدخال نصين للمقارنة!')
            return
        
        morse1 = self.converter.text_to_morse(text1)
        morse2 = self.converter.text_to_morse(text2)
        
        are_equal = morse1 == morse2
        
        result = f"""
⚖️ نتائج المقارنة:
• النص الأول: {len(text1)} حرف
• النص الثاني: {len(text2)} حرف
• شفرة مورس الأولى: {len(morse1)} حرف
• شفرة مورس الثانية: {len(morse2)} حرف
• النتيجة: {'✅ متطابقان' if are_equal else '❌ مختلفان'}
        """
        
        self.compare_result.setText(result.strip())
    
    def get_stylesheet(self):
        """تنسيقات CSS للواجهة"""
        return """
            QMainWindow {
                background-color: #f5f6fa;
            }
            QTabWidget::pane {
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #ecf0f1;
                color: #2c3e50;
                padding: 12px 25px;
                margin: 2px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
            }
            QTabBar::tab:selected {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, 
                            stop:0 #3498db, stop:1 #2980b9);
                color: white;
            }
            QTabBar::tab:hover {
                background-color: #5dade2;
                color: white;
            }
            QPushButton {
                background-color: #3498db;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 8px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #2980b9;
            }
            QPushButton:pressed {
                background-color: #21618c;
            }
            QTextEdit {
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                padding: 10px;
                background-color: white;
            }
            QTextEdit:focus {
                border: 2px solid #3498db;
            }
            QLineEdit {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                padding: 8px;
                background-color: white;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
            }
            QTableWidget {
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                gridline-color: #bdc3c7;
                background-color: white;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
            QTableWidget::item {
                padding: 8px;
            }
            QTableWidget::item:alternate {
                background-color: #ecf0f1;
            }
            QTableWidget::item:selected {
                background-color: #3498db;
                color: white;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #bdc3c7;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
            }
            QComboBox {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                padding: 5px;
                background-color: white;
            }
            QComboBox:hover {
                border: 2px solid #3498db;
            }
        """


def main():
    """الدالة الرئيسية لتشغيل البرنامج"""
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    
    # تعيين الخط الافتراضي لدعم العربية
    font = QFont('Arial', 10)
    app.setFont(font)
    
    # إنشاء وعرض النافذة الرئيسية
    window = MorseCodeGUI()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()