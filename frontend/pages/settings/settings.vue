<template>
  <view class="container">
    <view class="user-info" v-if="userInfo.nickname">
      <image class="avatar" :src="userInfo.avatar" mode="aspectFill"></image>
      <text class="nickname">{{ userInfo.nickname }}</text>
    </view>
    
    <view class="menu-list">
      <view class="menu-item" @click="goToHelp">
        <text class="menu-text">使用帮助</text>
        <text class="menu-arrow">></text>
      </view>
      
      <view class="menu-item" @click="clearCache">
        <text class="menu-text">清除缓存</text>
        <text class="menu-arrow">></text>
      </view>
      
      <view class="menu-item" @click="aboutUs">
        <text class="menu-text">关于我们</text>
        <text class="menu-arrow">></text>
      </view>
    </view>
    
    <button class="logout-btn" @click="logout" v-if="userInfo.token">退出登录</button>
  </view>
</template>

<script>
export default {
  data() {
    return {
      userInfo: {}
    }
  },
  onShow() {
    this.loadUserInfo()
  },
  methods: {
    loadUserInfo() {
      this.userInfo = {
        token: uni.getStorageSync('token'),
        nickname: uni.getStorageSync('nickname'),
        avatar: uni.getStorageSync('avatar')
      }
    },
    
    goToHelp() {
      uni.navigateTo({
        url: '/pages/help/help'
      })
    },
    
    clearCache() {
      uni.showModal({
        title: '提示',
        content: '确定要清除所有缓存数据吗？',
        success: (res) => {
          if (res.confirm) {
            this.$store.commit('report/CLEAR_HISTORY')
            uni.showToast({
              title: '清除成功',
              icon: 'success'
            })
          }
        }
      })
    },
    
    aboutUs() {
      uni.showModal({
        title: '关于我们',
        content: '体检检查单分析小程序 v1.0.0\n\n快速识别体检报告中的异常指标，提供专业的健康建议。',
        showCancel: false
      })
    },
    
    logout() {
      uni.showModal({
        title: '提示',
        content: '确定要退出登录吗？',
        success: (res) => {
          if (res.confirm) {
            this.$store.dispatch('user/logout')
            uni.reLaunch({
              url: '/pages/index/index'
            })
          }
        }
      })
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

.user-info {
  background: #fff;
  border-radius: 16rpx;
  padding: 40rpx;
  text-align: center;
  margin-bottom: 30rpx;
}

.avatar {
  width: 120rpx;
  height: 120rpx;
  border-radius: 60rpx;
  margin-bottom: 20rpx;
}

.nickname {
  display: block;
  font-size: 32rpx;
  color: #333;
}

.menu-list {
  background: #fff;
  border-radius: 16rpx;
  margin-bottom: 30rpx;
}

.menu-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 30rpx;
  border-bottom: 1rpx solid #eee;
}

.menu-item:last-child {
  border-bottom: none;
}

.menu-text {
  font-size: 28rpx;
  color: #333;
}

.menu-arrow {
  font-size: 28rpx;
  color: #999;
}

.logout-btn {
  background: #fff;
  color: #ff5722;
  border-radius: 50rpx;
  padding: 30rpx 0;
  font-size: 32rpx;
  border: none;
}
</style>
