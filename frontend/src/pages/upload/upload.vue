<template>
  <view class="container">
    <view class="upload-area" @click="chooseFile">
      <view class="upload-icon">+</view>
      <text class="upload-text">点击上传体检报告</text>
      <text class="upload-tip">支持JPG、PNG、PDF格式，最大10MB</text>
    </view>
    
    <view class="preview" v-if="previewPath">
      <image :src="previewPath" mode="aspectFit" class="preview-image"></image>
    </view>
    
    <button class="analyze-btn" @click="analyzeReport" :disabled="!previewPath" v-if="previewPath">
      开始分析
    </button>
    
    <view class="loading" v-if="analyzing">
      <view class="loading-text">正在分析中，请稍候...</view>
      <view class="loading-tip">{{ analysisStage }}</view>
    </view>
  </view>
</template>

<script>
import { uploadFile } from '@/utils/request.js'

export default {
  data() {
    return {
      previewPath: '',
      analyzing: false,
      analysisStage: ''
    }
  },
  methods: {
    chooseFile() {
      uni.chooseImage({
        count: 1,
        sizeType: ['compressed'],
        sourceType: ['album', 'camera'],
        success: (res) => {
          const tempFilePath = res.tempFilePaths[0]
          
          uni.getFileInfo({
            filePath: tempFilePath,
            success: (info) => {
              const fileSize = info.size
              if (fileSize > 10 * 1024 * 1024) {
                uni.showToast({
                  title: '文件大小不能超过10MB',
                  icon: 'none'
                })
                return
              }
              this.previewPath = tempFilePath
            }
          })
        }
      })
    },
    
    async analyzeReport() {
      if (!this.previewPath) return
      
      this.analyzing = true
      this.analysisStage = '正在上传文件...'
      
      try {
        this.analysisStage = '正在识别报告内容...'
        const res = await uploadFile(this.previewPath)
        
        if (res.code === 200) {
          this.analysisStage = '正在分析指标...'
          
          this.$store.commit('report/SET_CURRENT_REPORT', res.data)
          this.$store.commit('report/ADD_HISTORY', res.data)
          
          uni.showToast({
            title: '分析完成',
            icon: 'success'
          })
          
          setTimeout(() => {
            uni.navigateTo({
              url: '/pages/analysis/analysis'
            })
          }, 1000)
        } else {
          throw new Error(res.message || '分析失败')
        }
      } catch (e) {
        uni.showToast({
          title: e.message || '分析失败',
          icon: 'none'
        })
      } finally {
        this.analyzing = false
      }
    }
  }
}
</script>

<style scoped>
.container {
  padding: 40rpx 30rpx;
}

.upload-area {
  background: #fff;
  border: 4rpx dashed #ddd;
  border-radius: 20rpx;
  padding: 100rpx 40rpx;
  text-align: center;
  margin-bottom: 40rpx;
}

.upload-icon {
  font-size: 100rpx;
  color: #007AFF;
  margin-bottom: 20rpx;
}

.upload-text {
  display: block;
  font-size: 32rpx;
  color: #333;
  margin-bottom: 10rpx;
}

.upload-tip {
  display: block;
  font-size: 24rpx;
  color: #999;
}

.preview {
  margin-bottom: 40rpx;
}

.preview-image {
  width: 100%;
  height: 400rpx;
  border-radius: 16rpx;
}

.analyze-btn {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border-radius: 50rpx;
  padding: 30rpx 0;
  font-size: 32rpx;
  border: none;
}

.analyze-btn[disabled] {
  background: #ccc;
}

.loading {
  text-align: center;
  padding: 60rpx 0;
}

.loading-text {
  font-size: 32rpx;
  color: #333;
  margin-bottom: 20rpx;
}

.loading-tip {
  font-size: 28rpx;
  color: #666;
}
</style>
