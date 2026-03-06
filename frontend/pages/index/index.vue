<template>
  <view class="container">
    <view class="header">
      <text class="title">体检报告分析</text>
      <text class="subtitle">快速识别异常指标，守护您的健康</text>
    </view>
    
    <view class="action-card" @click="goToUpload">
      <view class="card-icon">+</view>
      <text class="card-title">上传体检报告</text>
      <text class="card-desc">支持图片和PDF格式</text>
    </view>
    
    <view class="quick-actions">
      <view class="action-item" @click="goToHistory">
        <text class="action-text">历史记录</text>
      </view>
      <view class="action-item" @click="goToHelp">
        <text class="action-text">使用帮助</text>
      </view>
    </view>
    
    <view class="tips">
      <text class="tips-title">温馨提示</text>
      <text class="tips-item">1. 请确保上传的体检报告清晰可读</text>
      <text class="tips-item">2. 系统会自动识别异常指标并给出建议</text>
      <text class="tips-item">3. 所有数据仅存储在本地，保护您的隐私</text>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {}
  },
  onLoad() {
    this.checkLogin()
  },
  methods: {
    checkLogin() {
      const token = uni.getStorageSync('token')
      if (!token) {
        this.login()
      }
    },
    async login() {
      try {
        const res = await uni.login()
        if (res.code) {
          const loginRes = await this.$request({
            url: '/api/auth/wechat-login',
            method: 'POST',
            data: { code: res.code }
          })
          
          if (loginRes.code === 200) {
            uni.setStorageSync('token', loginRes.data.token)
            uni.setStorageSync('openid', loginRes.data.openid)
          }
        }
      } catch (e) {
        console.error('登录失败', e)
      }
    },
    goToUpload() {
      uni.navigateTo({
        url: '/pages/upload/upload'
      })
    },
    goToHistory() {
      uni.switchTab({
        url: '/pages/history/history'
      })
    },
    goToHelp() {
      uni.navigateTo({
        url: '/pages/help/help'
      })
    }
  }
}
</script>

<style scoped>
.container {
  padding: 40rpx 30rpx;
}

.header {
  text-align: center;
  margin-bottom: 60rpx;
}

.title {
  display: block;
  font-size: 48rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.subtitle {
  display: block;
  font-size: 28rpx;
  color: #666;
}

.action-card {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 20rpx;
  padding: 60rpx 40rpx;
  text-align: center;
  margin-bottom: 40rpx;
  box-shadow: 0 8rpx 20rpx rgba(102, 126, 234, 0.3);
}

.card-icon {
  font-size: 80rpx;
  color: #fff;
  margin-bottom: 20rpx;
}

.card-title {
  display: block;
  font-size: 36rpx;
  font-weight: bold;
  color: #fff;
  margin-bottom: 10rpx;
}

.card-desc {
  display: block;
  font-size: 24rpx;
  color: rgba(255, 255, 255, 0.8);
}

.quick-actions {
  display: flex;
  justify-content: space-between;
  margin-bottom: 40rpx;
}

.action-item {
  flex: 1;
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  text-align: center;
  margin: 0 10rpx;
  box-shadow: 0 4rpx 12rpx rgba(0, 0, 0, 0.08);
}

.action-text {
  font-size: 28rpx;
  color: #333;
}

.tips {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
}

.tips-title {
  display: block;
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.tips-item {
  display: block;
  font-size: 26rpx;
  color: #666;
  margin-bottom: 10rpx;
  line-height: 1.6;
}
</style>
