<template>
  <view class="container">
    <view class="help-section">
      <text class="section-title">使用指南</text>
      
      <view class="help-item">
        <text class="item-title">1. 上传体检报告</text>
        <text class="item-content">点击首页的"上传体检报告"按钮，选择体检报告图片或PDF文件进行上传。建议拍摄清晰的报告照片，确保文字清晰可读。</text>
      </view>
      
      <view class="help-item">
        <text class="item-title">2. 查看分析结果</text>
        <text class="item-content">系统会自动识别体检报告中的指标，并标记出异常项。点击异常指标可查看详细的健康影响和建议措施。</text>
      </view>
      
      <view class="help-item">
        <text class="item-title">3. 历史记录</text>
        <text class="item-content">在"历史"页面可以查看所有上传过的体检报告，方便对比不同时间的体检结果。</text>
      </view>
      
      <view class="help-item">
        <text class="item-title">4. 数据隐私</text>
        <text class="item-content">所有体检报告数据仅存储在您的设备本地，服务器仅做临时处理，分析完成后立即删除。您的隐私得到充分保护。</text>
      </view>
    </view>
    
    <view class="help-section">
      <text class="section-title">常见问题</text>
      
      <view class="help-item">
        <text class="item-title">Q: 支持哪些文件格式？</text>
        <text class="item-content">A: 支持JPG、PNG、PDF格式，文件大小不超过10MB。</text>
      </view>
      
      <view class="help-item">
        <text class="item-title">Q: OCR识别不准确怎么办？</text>
        <text class="item-content">A: 请确保上传的图片清晰、光线充足、文字完整。如识别不准确，可重新拍摄后上传。</text>
      </view>
      
      <view class="help-item">
        <text class="item-title">Q: 分析结果准确吗？</text>
        <text class="item-content">A: 系统提供的分析建议仅供参考，不能替代医生的专业诊断。如有健康问题，请及时就医。</text>
      </view>
    </view>
    
    <view class="contact">
      <text class="contact-text">如有其他问题，请联系客服</text>
    </view>
  </view>
</template>

<script>
export default {
  data() {
    return {}
  }
}
</script>

<style scoped>
.container {
  padding: 30rpx;
  background: #f8f8f8;
  min-height: 100vh;
}

.help-section {
  background: #fff;
  border-radius: 16rpx;
  padding: 30rpx;
  margin-bottom: 30rpx;
}

.section-title {
  display: block;
  font-size: 32rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 20rpx;
}

.help-item {
  margin-bottom: 25rpx;
}

.item-title {
  display: block;
  font-size: 28rpx;
  font-weight: bold;
  color: #333;
  margin-bottom: 10rpx;
}

.item-content {
  display: block;
  font-size: 26rpx;
  color: #666;
  line-height: 1.6;
}

.contact {
  text-align: center;
  padding: 40rpx 0;
}

.contact-text {
  font-size: 26rpx;
  color: #999;
}
</style>
