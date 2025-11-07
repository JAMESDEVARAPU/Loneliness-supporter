# Elderly Loneliness Detection App

A comprehensive AI-powered mental wellness application designed to detect depression and loneliness patterns in elderly individuals, providing clinical insights for healthcare providers.

## 🌟 Features

### For Users
- **Multi-language Support** - English, Hindi, Telugu
- **Text Analysis** - AI-powered loneliness risk assessment
- **Voice Input** - Speech-to-text emotional analysis
- **Mood Tracking** - Daily mood and emotion logging
- **Personal Reports** - Track wellness journey over time
- **Secure Authentication** - Email/phone registration and login

### For Healthcare Providers
- **Medical Reports** - Comprehensive clinical assessments
- **Depression Risk Analysis** - Evidence-based scoring system
- **Loneliness Pattern Detection** - Social isolation indicators
- **DSM-5 Considerations** - Diagnostic criteria alignment
- **Clinical Recommendations** - Treatment pathway suggestions
- **Crisis Intervention Alerts** - High-risk patient identification

## 🏗️ Architecture

### Backend (Python FastAPI)
- **AI Models** - Keyword-based loneliness detection
- **Database** - SQLite for user data and analytics
- **Authentication** - Secure user management
- **Medical Reports** - Clinical assessment generator
- **Multi-language** - Recommendation system

### Frontend (React.js)
- **Responsive Design** - Mobile-friendly interface
- **Real-time Analysis** - Instant feedback
- **Data Visualization** - Charts and progress tracking
- **User Dashboard** - Comprehensive wellness tools
- **Medical Interface** - Healthcare provider reports

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup
```bash
cd src/api
pip install fastapi uvicorn pydantic
python main.py
```
Server runs on: http://localhost:8000

### Frontend Setup
```bash
cd frontend/elderly-wellness-app
npm install
npm start
```
App runs on: http://localhost:3000

## 📊 Medical Report Features

### Depression Assessment
- **Risk Scoring** - 0-10 clinical scale
- **Mood Pattern Analysis** - Trend identification
- **Clinical Indicators** - Evidence-based markers
- **DSM-5 Alignment** - Diagnostic considerations

### Loneliness Analysis
- **Social Isolation Patterns** - Behavioral indicators
- **Risk Stratification** - LOW, MODERATE, HIGH
- **Intervention Urgency** - ROUTINE, SOON, IMMEDIATE
- **Keyword Analysis** - Language pattern detection

### Clinical Recommendations
- **Immediate Actions** - Crisis intervention protocols
- **Therapy Suggestions** - CBT, IPT, group therapy
- **Medication Considerations** - SSRI/SNRI options
- **Lifestyle Interventions** - Holistic care approach

## 🔒 Security & Privacy

- **Password Hashing** - SHA256 encryption
- **Data Protection** - Secure database storage
- **HIPAA Considerations** - Healthcare data compliance
- **User Consent** - Transparent data usage

## 🌍 Multi-language Support

- **English** - Full feature support
- **Hindi** - हिंदी भाषा समर्थन
- **Telugu** - తెలుగు భాష మద్దతు

## 📈 Analytics & Insights

### User Metrics
- Mood trends and patterns
- Risk level distribution
- Engagement frequency
- Progress tracking

### Clinical Metrics
- Depression risk scores
- Loneliness indicators
- Treatment recommendations
- Monitoring frequency

## 🛠️ API Endpoints

### Authentication
- `POST /auth/register` - User registration
- `POST /auth/login` - User login

### Analysis
- `POST /analyze/text` - Text loneliness analysis
- `POST /mood/submit` - Mood data submission

### Reports
- `GET /report/{user_id}` - User wellness report
- `GET /medical-report/{user_id}` - Clinical assessment

### Health
- `GET /health` - System status check

## 🧪 Testing

### Sample Test User
- **Email**: test@test.com
- **Password**: 123456

### Medical Report Testing
- **Patient ID**: 1
- **Sample Data**: Depression and loneliness indicators
- **Report Period**: 7-90 days

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Medical Disclaimer

This application is designed as a supportive tool for healthcare providers and should not replace professional medical diagnosis or treatment. Always consult qualified healthcare professionals for serious mental health concerns.

## 🆘 Crisis Resources

If you or someone you know is in crisis:
- **National Suicide Prevention Lifeline**: 988
- **Crisis Text Line**: Text HOME to 741741
- **Emergency Services**: 911

## 📞 Support

For technical support or questions:
- Create an issue in this repository
- Contact: [your-email@example.com]

## 🙏 Acknowledgments

- Mental health professionals for clinical guidance
- Elderly community for feedback and testing
- Open source contributors and libraries
- Healthcare organizations for validation

---

**Built with ❤️ for elderly mental wellness and healthcare providers**