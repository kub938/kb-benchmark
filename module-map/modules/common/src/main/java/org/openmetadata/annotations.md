# common/src/main/java/org/openmetadata/annotations

생성되는 Java 클래스에 Deprecated, MaskedField, ExposedField, PasswordField 어노테이션을 붙이는 jsonschema2pojo 어노테이터와 Jackson introspector 모음.

## DeprecatedAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java

## ExposedAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ ExposedField.java

## ExposedField.java
- 이 파일을 씀 (3): common/src/main/java/org/openmetadata/annotations/ ExposedAnnotator.java, OnlyExposedFieldAnnotationIntrospector.java; common/src/main/java/org/openmetadata/annotations/utils/ AnnotationChecker.java

## IgnoreMaskedFieldAnnotationIntrospector.java
- 이 파일을 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ MaskedField.java

## MaskedAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ MaskedField.java

## MaskedField.java
- 이 파일을 씀 (2): common/src/main/java/org/openmetadata/annotations/ IgnoreMaskedFieldAnnotationIntrospector.java, MaskedAnnotator.java

## OnlyExposedFieldAnnotationIntrospector.java
- 이 파일을 씀 (1): openmetadata-spec/src/main/java/org/openmetadata/schema/utils/ JsonUtils.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ ExposedField.java

## OpenMetadataAnnotator.java
- 이 파일이 씀 (4): common/src/main/java/org/openmetadata/annotations/ DeprecatedAnnotator.java, ExposedAnnotator.java, MaskedAnnotator.java, PasswordAnnotator.java

## PasswordAnnotator.java
- 이 파일을 씀 (1): common/src/main/java/org/openmetadata/annotations/ OpenMetadataAnnotator.java
- 이 파일이 씀 (1): common/src/main/java/org/openmetadata/annotations/ PasswordField.java

## PasswordField.java
- 이 파일을 씀 (3): common/src/main/java/org/openmetadata/annotations/ PasswordAnnotator.java; service:secrets/ SecretsManager.java; service:secrets/masker/ PasswordEntityMasker.java
