<template>
  <view class="container">
    <view class="summary-card">
      <view class="summary-title">总体评估</view>
      <view class="summary-text">{{ report.overall_assessment || '暂无评估' }}</view>
      <view class="summary-stats">
        <view class="stat-item">
          <text class="stat-label">异常指标</text>
          <text class="stat-value">{{ abnormalCount }}</text>
        </view>
        <view class="stat-item">
          <text class="stat-label">正常指标</text>
          <text class="stat-value">{{ normalCount }}</text>
        </view>
      </view>
    </view>
    
    <view class="attention-card" v-if="report.attention_points && report.attention_points.length">
      <view class="attention-title">重点关注</view>
      <view class="attention-list">
        <text class="attention-item" v-for="(point, index) in report.attention_points" :key="index">
          {{ point }}
        </text>
      </view>
    </view>
    
    <view class="indicators-section">
      <view class="section-title">异常指标详情</view>
      <view class="indicator-item" v-for="item in analysisResults" :key="item.indicator_name" @click="toggleDetail(item)">
        <view class="indicator-header">
          <view class="indicator-name">{{ item.indicator_name }}</view>
          <view class="indicator-severity" :class="getSeverityClass(item.severity)">
            {{ item.severity }}
          </view>
        </view>
        
        <view class="indicator-info">
          <text class="info-label">当前值：</text>
          <text class="info-value">{{ item.current_value }}</text>
        </view>
        
        <view class="indicator-info">
          <text class="info-label">参考范围：</text>
          <text class="info-value">{{ item.reference_range }}</text>
        </view>
        
        <view class="indicator-detail" v-if="item.showDetail">
          <view class="detail-section">
            <text class="detail-title">健康影响</text>
            <text class="detail-text">{{ item.health_impact }}</text>
          </view>
          
          <view class="detail-section">
            <text class="detail-title">建议措施</text>
            <view class="suggestions">
              <text class="suggestion-item" v-for="(suggestion, index) in item.suggestions" :key="index">
                {{ index + 1 }}. {{ suggestion }}
              </text>
            </view>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      report: {}
    }
  },
  computed: {
    analysisResults() {
      return this.report.analysis_results || []
    },
    abnormalCount() {
      const indicators = this.report.indicators || []
      return indicators.filter(i => i.status !== 'normal').length
    },
    normalCount() {
      const indicators = this.report.indicators || []
      return indicators.filter(i => i.status === 'normal').length
    }
  },
  onLoad() {
    this.report = this.$store.state.report.currentReport || {}
    
    if (!this.report.analysis_results) {
      uni.showToast({
        title: '暂无分析数据',
        icon: 'none'
      })
      setTimeout(() => {
        uni.navigateBack()
      }, 1500)
    }
  },
  methods: {
    toggleDetail(item) {
      item.showDetail = !item.showDetail
    },
    getSeverityClass(severity) {
      if (severity.includes('偏高')) return 'severity-high'
      if (severity.includes('偏低')) return 'severity-low'
      return 'severity-normal'
    }
  }
}
</script>

<style scoped>
.container {
  padding: 30rpx;
  background: #f8f8f8;
  min-height: 100vh;
}

.summary-card {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 30rpx;
}

.summary-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.summary-text {
  font-size: 28rpx;
  color: #666;
  line-height: 1.6;
  margin-bottom: 20rpx;
}

.summary-stats {
  display: flex;
  justify-content: space-around;
  padding-top: 20rpx;
  border-top: 1rpx solid #eee;
}

.stat-item {
  text-align: center;
}

.stat-label {
  display: block;
  font-size: 24rpx;
  color: #999;
  margin-bottom: 10rpx;
}

.stat-value {
  display: block;
  font-size: 40rpx;
  font-weight: bold;
  color: #007AFF;
}

.attention-card {
  background: #fff3cd;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 30rpx;
}

.attention-title {
  font-size: 28rpx;
  font-weight: bold;
  color: #856404;
  margin-bottom: 15rpx;
}

.attention-item {
  display: block;
  font-size: 26rpx;
  color: #856404;
  margin-bottom: 8rpx;
}

.indicators-section {
  margin-bottom: 30rpx;
}

.section-title {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.indicator-item {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
}

.indicator-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20rpx;
}

.indicator-name {
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
}

.indicator-severity {
  font-size: 24rpx;
  padding: 8rpx 16rpx;
  border-radius: 20rpx;
}

.severity-high {
  background: #ffe0e0;
  color: #d32f2f;
}

.severity-low {
  background: #e3f2fd;
  color: #1976d2;
}

.severity-normal {
  background: #e8f5e9;
  color: #388e3c;
}

.indicator-info {
  margin-bottom: 15rpx;
}

.info-label {
  font-size: 26rpx;
  color: #999;
}

.info-value {
  font-size: 26rpx;
  color: #333;
}

.indicator-detail {
  margin-top: 20rpx;
  padding-top: 20rpx;
  border-top: 1rpx solid #eee;
}

.detail-section {
  margin-bottom: 20rpx;
}

.detail-title {
  display: block;
  font-size: 28rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 10rpx;
}

.detail-text {
  display: block;
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
}

.suggestion-item {
  display: block;
  font-size: 26rpx;
  color: #666;
  line-height: 1.8;
  margin-bottom: 8rpx;
}
</style>
