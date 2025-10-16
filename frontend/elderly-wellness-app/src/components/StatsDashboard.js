import React from 'react';
import { PieChart, Pie, Cell, BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar, LineChart, Line } from 'recharts';
import './StatsDashboard.css';

function StatsDashboard() {
  const moodDistribution = [
    { name: 'Excellent (8-10)', value: 35, color: '#27ae60' },
    { name: 'Good (6-7)', value: 40, color: '#3498db' },
    { name: 'Fair (4-5)', value: 20, color: '#f39c12' },
    { name: 'Low (1-3)', value: 5, color: '#e74c3c' }
  ];

  const weeklyTrend = [
    { day: 'Mon', mood: 7, activity: 8, wellness: 75 },
    { day: 'Tue', mood: 6, activity: 7, wellness: 70 },
    { day: 'Wed', mood: 8, activity: 9, wellness: 85 },
    { day: 'Thu', mood: 7, activity: 8, wellness: 78 },
    { day: 'Fri', mood: 9, activity: 10, wellness: 92 },
    { day: 'Sat', mood: 8, activity: 9, wellness: 88 },
    { day: 'Sun', mood: 7, activity: 7, wellness: 75 }
  ];

  const wellnessFactors = [
    { factor: 'Social Connection', score: 75 },
    { factor: 'Physical Activity', score: 60 },
    { factor: 'Mental Health', score: 80 },
    { factor: 'Sleep Quality', score: 70 },
    { factor: 'Nutrition', score: 85 },
    { factor: 'Stress Level', score: 65 }
  ];

  const monthlyProgress = [
    { month: 'Week 1', score: 65 },
    { month: 'Week 2', score: 70 },
    { month: 'Week 3', score: 75 },
    { month: 'Week 4', score: 82 }
  ];

  return (
    <div className="stats-dashboard card">
      <h2>📊 Comprehensive Wellness Analytics</h2>
      <p>Deep insights into your mental health journey</p>

      <div className="stats-grid">
        <div className="stat-card">
          <div className="stat-icon">📈</div>
          <div className="stat-content">
            <h3>7.5</h3>
            <p>Average Mood</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">🎯</div>
          <div className="stat-content">
            <h3>85%</h3>
            <p>Wellness Score</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">🔥</div>
          <div className="stat-content">
            <h3>14</h3>
            <p>Day Streak</p>
          </div>
        </div>

        <div className="stat-card">
          <div className="stat-icon">✅</div>
          <div className="stat-content">
            <h3>28</h3>
            <p>Total Check-ins</p>
          </div>
        </div>
      </div>

      {/* Mood Distribution Pie Chart */}
      <div className="chart-section">
        <h3>🥧 Mood Distribution (Last 30 Days)</h3>
        <ResponsiveContainer width="100%" height={350}>
          <PieChart>
            <Pie
              data={moodDistribution}
              cx="50%"
              cy="50%"
              labelLine={false}
              label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
              outerRadius={100}
              fill="#8884d8"
              dataKey="value"
              animationBegin={0}
              animationDuration={800}
            >
              {moodDistribution.map((entry, index) => (
                <Cell key={`cell-${index}`} fill={entry.color} />
              ))}
            </Pie>
            <Tooltip />
          </PieChart>
        </ResponsiveContainer>
      </div>

      {/* Weekly Trend Bar Chart */}
      <div className="chart-section">
        <h3>📊 Weekly Mood & Activity Trend</h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={weeklyTrend}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="day" />
            <YAxis domain={[0, 10]} />
            <Tooltip />
            <Legend />
            <Bar dataKey="mood" fill="#667eea" radius={[10, 10, 0, 0]} />
            <Bar dataKey="activity" fill="#764ba2" radius={[10, 10, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Monthly Progress Line Chart */}
      <div className="chart-section">
        <h3>📈 Monthly Wellness Progress</h3>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={monthlyProgress}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="month" />
            <YAxis domain={[0, 100]} />
            <Tooltip />
            <Legend />
            <Line 
              type="monotone" 
              dataKey="score" 
              stroke="#27ae60" 
              strokeWidth={3}
              dot={{ fill: '#27ae60', r: 6 }}
              activeDot={{ r: 8 }}
              name="Wellness Score"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Wellness Radar Chart */}
      <div className="chart-section">
        <h3>🎯 Wellness Factors Analysis</h3>
        <ResponsiveContainer width="100%" height={400}>
          <RadarChart data={wellnessFactors}>
            <PolarGrid />
            <PolarAngleAxis dataKey="factor" />
            <PolarRadiusAxis domain={[0, 100]} />
            <Radar
              name="Your Score"
              dataKey="score"
              stroke="#667eea"
              fill="#667eea"
              fillOpacity={0.6}
            />
            <Tooltip />
          </RadarChart>
        </ResponsiveContainer>
      </div>

      {/* Insights */}
      <div className="insights-section">
        <h3>💡 AI-Powered Insights</h3>
        <div className="insights-grid">
          <div className="insight-card positive">
            <span className="insight-icon">🎉</span>
            <div>
              <strong>Great Progress!</strong>
              <p>Your mood has improved 25% this week</p>
            </div>
          </div>
          <div className="insight-card warning">
            <span className="insight-icon">⚠️</span>
            <div>
              <strong>Action Needed</strong>
              <p>Physical activity is below target. Try a 15-min walk</p>
            </div>
          </div>
          <div className="insight-card info">
            <span className="insight-icon">📚</span>
            <div>
              <strong>Best Timing</strong>
              <p>Your check-ins are most positive at 9-11 AM</p>
            </div>
          </div>
          <div className="insight-card positive">
            <span className="insight-icon">🌟</span>
            <div>
              <strong>Social Boost</strong>
              <p>Social connections increased 40% - Keep it up!</p>
            </div>
          </div>
        </div>
      </div>

      {/* Achievements */}
      <div className="achievements-section">
        <h3>🏆 Your Achievements</h3>
        <div className="achievements-grid">
          <div className="achievement-card unlocked">
            <span className="achievement-badge">🌟</span>
            <p>7-Day Streak</p>
          </div>
          <div className="achievement-card unlocked">
            <span className="achievement-badge">💪</span>
            <p>Wellness Warrior</p>
          </div>
          <div className="achievement-card unlocked">
            <span className="achievement-badge">🎯</span>
            <p>Goal Crusher</p>
          </div>
          <div className="achievement-card locked">
            <span className="achievement-badge">🔒</span>
            <p>30-Day Master</p>
          </div>
        </div>
      </div>
    </div>
  );
}

export default StatsDashboard;