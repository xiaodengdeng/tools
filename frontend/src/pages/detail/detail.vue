<template>
  <view class="container">
    <analysis :report="report"></analysis>
  </view>
</template>

<script>
export default {
  data() {
    return {
      report: {}
    }
  },
  onLoad() {
    this.report = this.$store.state.report.currentReport || {}
    
    if (!this.report.analysis_results) {
      uni.showToast({
        title: '暂无详情数据',
        icon: 'none'
      })
      setTimeout(() => {
        uni.navigateBack()
      }, 1500)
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
</style>
