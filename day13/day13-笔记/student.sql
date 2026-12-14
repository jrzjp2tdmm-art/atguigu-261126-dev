/*
 Navicat Premium Data Transfer

 Source Server         : conn_01
 Source Server Type    : MySQL
 Source Server Version : 80026 (8.0.26)
 Source Host           : localhost:3306
 Source Schema         : ai1126

 Target Server Type    : MySQL
 Target Server Version : 80026 (8.0.26)
 File Encoding         : 65001

 Date: 14/12/2026 10:43:17
*/

SET NAMES utf8mb4;
SET FOREIGN_KEY_CHECKS = 0;

-- ----------------------------
-- Table structure for student
DROP TABLE IF EXISTS `student`;
CREATE TABLE `student`  (
  `sid` int NULL DEFAULT NULL,
  `sname` varchar(255) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL,
  `sex` varchar(1) CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci NULL DEFAULT NULL
) ENGINE = InnoDB CHARACTER SET = utf8mb4 COLLATE = utf8mb4_general_ci ROW_FORMAT = Dynamic;

-- ----------------------------
-- Records of student
-- ----------------------------
INSERT INTO `student` VALUES (1001, '赵四', '男');
INSERT INTO `student` VALUES (1002, '大拿', '男');
INSERT INTO `student` VALUES (1003, '小宝', '男');
INSERT INTO `student` VALUES (1004, '富贵', '男');

SET FOREIGN_KEY_CHECKS = 1;
