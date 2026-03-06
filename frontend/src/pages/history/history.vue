<template>
  <view class="container">
    <view class="empty-state" v-if="historyList.length === 0">
      <text class="empty-text">暂无历史记录</text>
    </view>
    
    <view class="history-list" v-else>
      <view class="history-item" v-for="item in historyList" :key="item.id" @click="viewDetail(item)">
        <view class="item-header">
          <text class="item-time">{{ formatTime(item.uploadTime) }}</text>
          <text class="item-abnormal">{{ item.attention_points?.length || 0 }}项异常</text>
        </view>
        <view class="item-assessment">{{ item.overall_assessment || '暂无评估' }}</view>
        <view class="item-actions">
          <text class="action-btn" @click.stop="deleteHistory(item.id)">删除</text>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {
      historyList: []
    }
  },
  onShow() {
    this.loadHistory()
  },
  methods: {
    loadHistory() {
      this.historyList = uni.getStorageSync('reportHistory') || []
    },
    
    formatTime(timeStr) {
      const date = new Date(timeStr)
      const year = date.getFullYear()
      const month = String(date.getMonth() + 1).padStart(2, '0')
      const day = String(date.getDate()).padStart(2, '0')
      const hour = String(date.getHours()).padStart(2, '0')
      const minute = String(date.getMinutes()).padStart(2, '0')
      return `${year}-${month}-${day} ${hour}:${minute}`
    },
    
    viewDetail(item) {
      this.$store.commit('report/SET_CURRENT_REPORT', item)
      uni.navigateTo({
        url: '/pages/detail/detail'
      })
    },
    
    deleteHistory(id) {
      uni.showModal({
        title: '提示',
        content: '确定要删除这条记录吗？',
        success: (res) => {
          if (res.confirm) {
            this.$store.commit('report/DELETE_HISTORY', id)
            this.loadHistory()
            uni.showToast({
              title: '删除成功',
              icon: 'success'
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

.empty-state {
  text-align: center;
  padding: 200rpx 0;
}

.empty-text {
  font-size: 28rpx;
  color: #999;
}

.history-list {
  margin-bottom: 30rpx;
}

.history-item {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 20rpx;
}

.item-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 15rpx;
}

.item-time {
  font-size: 24rpx;
  color: #999;
}

.item-abnormal {
  font-size: 24rpx;
  color: #ff5722;
  background: #ffeb3b;
  padding: 4rpx 12rpx;
  border-radius: 20rpx;
}

.item-assessment {
  font-size: 28rpx;
  color: #333;
  line-height: 1.6;
  margin-bottom: 15rpx;
}

.item-actions {
  text-align: right;
  padding-top: 15rpx;
  border-top: 1rpx solid #eee;
}

.action-btn {
  font-size: 26rpx;
  color: #ff5722;
  margin-left: 30rpx;
}
</style>
