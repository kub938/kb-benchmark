## 문제

SMTP 비밀번호를 `fernet:my-password` 처럼 `fernet:` 으로 시작하는 값으로 저장하면, 서버가 암호화하지 않고 평문 그대로 DB 에 저장한다. 이후 이메일 설정을 읽을 때 복호화에 실패해 설정이 기본값(이메일 꺼짐)으로 보이고, 같은 설정을 다시 저장하는 요청도 계속 실패한다. 기대 동작은 서버가 만든 토큰이 아닌 `fernet:` 비밀번호를 저장 시점에 400 으로 거절하고 이유를 알리는 것이다.

## 문제 원인

원인은 "`fernet:` 로 시작하면 이미 암호화된 값"이라는 접두사 판정 하나를 저장 경로와 읽기 경로가 모두 그대로 믿는 데 있다. 두 단계로 이어진다.

1. **저장 단계 (평문 저장)**: `SystemRepository.prepareSettingForUpdate` 가 이메일 설정이면 `encryptEmailSetting` 을 부르고(`SystemRepository.java:935-940`), 이 함수는 `Fernet.encryptIfApplies` 를 쓴다(`SystemRepository.java:1221-1227`). `encryptIfApplies` 는 `isTokenized(secret)` 이 참이면 암호화하지 않고 값을 그대로 돌려준다(`Fernet.java:152-154`). `isTokenized` 는 `startsWith("fernet:")` 만 본다(`Fernet.java:113-115`). 그래서 사용자가 입력한 `fernet:my-password` 는 서버가 만든 토큰이 아닌데도 그대로 저장된다. 이메일 설정에는 인증 설정과 달리 "서버가 만들지 않은 암호화 값 거절" 검사가 없다. `SettingsSecrets.rejectForeignEncryptedSecrets` 는 `SystemResource.preserveMaskedSecuritySecrets` 에서 AUTHENTICATION_CONFIGURATION 에만 호출된다(`SystemResource.java:1475-1478`).
2. **읽기 단계 (복호화 실패)**: `decryptEmailSetting` 은 `isTokenized` 가 참이면 `Fernet.decrypt` 를 부른다(`SystemRepository.java:1229-1235`). 평문 `fernet:my-password` 는 `Token.fromString` 에서 예외가 난다(`Fernet.java:122-125`). 이 예외가 두 곳에서 서로 다르게 처리된다.
   - `getEmailConfigInternal` 은 예외를 잡아 로그만 남기고 `null` 을 돌려준다(`SystemRepository.java:597-608`). `SettingsCache.fetch` 는 `null` 이면 기본 SMTP 설정을 돌려준다(`SettingsCache.java:789-795`). 이메일이 조용히 꺼진 것처럼 보이는 이유다.
   - `preserveEmailSettings` 는 저장된 값을 `decryptEmailSetting` 으로 읽는데 예외를 잡지 않는다(`SystemRepository.java:767-771`). `createOrUpdate`(`:650`), `patchSetting`(`:707`), `replaceSettingIfCurrent`(`:922`) 가 모두 이 함수를 먼저 부르므로, 이미 잘못 저장된 서버에서는 올바른 비밀번호로 다시 저장하려 해도 저장 전에 예외가 난다.

두 단계는 이어져 있다. 1단계가 없으면(저장 시점에 거절하면) 2단계의 깨진 값이 생기지 않는다. 다만 이미 저장된 서버를 복구하려면 2단계(읽기 실패 허용)도 따로 고쳐야 한다.

## 결과

`fernet:` 로 시작하는 비밀번호는 암호화 없이 평문으로 DB 에 남는다. 그 뒤 `EmailUtil` 이 읽는 SMTP 설정이 기본값으로 바뀌어 메일 발송이 조용히 멈추고, 관리자는 설정 저장이 계속 실패해 DB 를 직접 고쳐야 한다.

## 모듈 관계

- SystemResource.createOrUpdateSetting → SystemRepository.createOrUpdate: 설정 저장 API 가 저장소를 부른다 (`SystemResource.java:819`, `:863`)
- SystemRepository.createOrUpdate → SystemRepository.preserveEmailSettings: 저장 전에 저장된 이메일 설정을 복호화해 템플릿과 마스킹된 비밀번호를 복원한다 [이슈 지점] (`SystemRepository.java:650`)
- SystemRepository.createOrUpdate → SystemRepository.updateSetting → prepareSettingForUpdate: 모든 설정 쓰기가 거치는 준비 단계 (`SystemRepository.java:651`, `:865-870`, `:934`)
- SystemRepository.prepareSettingForUpdate → SystemRepository.encryptEmailSetting: 이메일 비밀번호를 암호화한다 [이슈 지점] (`SystemRepository.java:939`)
- SystemRepository.encryptEmailSetting → Fernet.encryptIfApplies: `fernet:` 접두사면 암호화를 건너뛴다 [이슈 지점] (`SystemRepository.java:1223`)
- SystemRepository.getEmailConfigInternal → SystemRepository.decryptEmailSetting → Fernet.decrypt: 읽을 때 접두사만 보고 복호화해 예외가 난다 [이슈 지점] (`SystemRepository.java:601`, `:1230-1231`)
- SettingsCache.fetch → SystemRepository.getEmailConfigInternal: 캐시가 이메일 설정을 불러오고 `null` 이면 기본값을 쓴다 (`SettingsCache.java:790-795`)
- SystemRepository.replaceSettingIfCurrent → preserveEmailSettings: `SettingsSourceService`(배포 설정 병합), `SettingsCache`, `RbacPreferencesResource` 도 이 경로로 저장한다 (`SettingsSourceService.java:130`, `SettingsCache.java:848`)
- EmailUtil → SettingsCache.getSetting(EMAIL_CONFIGURATION): 메일 발송 쪽이 설정을 읽는다 (`EmailUtil.java:396`)
- SystemResource.preserveMaskedSecuritySecrets → SettingsSecrets.rejectForeignEncryptedSecrets: 인증 설정에만 있는 거절 검사로, 이메일에는 적용되지 않는다 (`SystemResource.java:1475`)

## 동작 흐름

1. Fernet 키가 설정된 서버에서 관리자가 이메일 설정의 비밀번호를 `fernet:my-password` 로 저장한다 (`PUT` 설정 API → `SystemRepository.createOrUpdate`).
2. `createOrUpdate` 가 `preserveEmailSettings` 를 부른다. 처음 저장이면 저장된 값이 없어 통과한다.
3. `prepareSettingForUpdate` 가 `encryptEmailSetting` → `Fernet.encryptIfApplies` 를 부른다. `isTokenized("fernet:my-password")` 가 참이라 암호화하지 않고 반환한다. [증상 발생: 평문 저장]
4. `dao.insertSettings` 가 평문 `fernet:my-password` 를 DB 에 쓴다.
5. 캐시가 다시 로드될 때 `SettingsCache.fetch` 가 `getEmailConfigInternal` 을 부른다. `decryptEmailSetting` 이 `Fernet.decrypt` 를 부르고 `Token.fromString` 이 예외를 던진다.
6. `getEmailConfigInternal` 이 예외를 잡고 `null` 을 반환하고, 캐시가 기본 SMTP 설정을 돌려준다. [증상 발생: 이메일이 꺼진 기본값으로 보임]
7. 관리자가 비밀번호를 고쳐 다시 저장한다. `preserveEmailSettings` 가 저장된 값을 `decryptEmailSetting` 으로 복호화하다 예외를 던지고 저장이 실패한다. [증상 발생: 재저장 실패]

## 모듈별 상세

### openmetadata-service/src/main/java/org/openmetadata/service/fernet/Fernet.java

- 종류: 싱글톤 서비스(암호화 유틸)
- 역할: 문자열 비밀값을 `fernet:` 접두사가 붙은 토큰으로 암호화·복호화한다.
- 입력: 평문 또는 `fernet:...` 문자열
- 동작: `isTokenized` 는 접두사만 검사한다. `encryptIfApplies` 는 접두사가 있으면 암호화를 건너뛰고, `decrypt` 는 접두사를 떼어 `Token.fromString` 으로 해석한다. 접두사가 사용자 입력과 서버 토큰을 구분하지 못한다.
- 출력: 토큰 문자열, 복호화된 평문, 또는 예외
- 이슈 관계: 접두사 판정의 근원. 이 파일을 바꾸면 시크릿 전반(`ConnectionSecretsGuard`, `SecretsManager`, 알림 채널 등 `isTokenized` 호출처 40여 곳)이 영향받으므로 이메일 쪽 검증을 `SystemRepository` 에서 하는 편이 범위가 좁다.

```java
113   public static boolean isTokenized(String tokenized) {
114     return tokenized != null && tokenized.startsWith(FERNET_PREFIX);
115   }
...
147   public String decryptIfApplies(String value) {
148     return Fernet.isTokenized(value) ? decrypt(value) : value;
149   }
...
152   public String encryptIfApplies(@NonNull String secret) {
153     return isTokenized(secret) ? secret : encrypt(secret);   // 문제: 접두사만 있으면 평문 그대로 통과
154   }
```

### openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/SystemRepository.java

- 종류: 저장소(설정 저장·조회)
- 역할: 시스템 설정의 저장, 조회, 패치를 맡고 이메일·Slack 설정 비밀값을 암호화·복호화한다.
- 입력: `Settings`(이메일은 `SmtpSettings`), 저장된 JSON
- 동작: 저장 때 `preserveEmailSettings` → `prepareSettingForUpdate` → `encryptEmailSetting` 순서로 부른다. 읽을 때는 `getEmailConfigInternal` 이 `decryptEmailSetting` 을 부르고 예외를 삼킨다.
- 출력: DB 에 저장된 JSON, 복호화된 `Settings` 또는 `null`
- 이슈 관계: **고칠 곳.** 저장 시 거절 검사를 넣을 자리가 `prepareSettingForUpdate` 의 이메일 분기이고, 복구를 위해 `preserveEmailSettings` 의 복호화를 실패 허용으로 바꿔야 한다.

```java
934   private String prepareSettingForUpdate(final Settings setting, final JsonNode stored) {
935     if (setting.getConfigType() == SettingsType.EMAIL_CONFIGURATION) {
936       SmtpSettings emailConfig =
937           JsonUtils.convertValue(setting.getConfigValue(), SmtpSettings.class);
938       if (!nullOrEmpty(emailConfig.getPassword())) {
939         setting.setConfigValue(encryptEmailSetting(emailConfig));   // 접두사면 그대로 저장
940       }
...
1221   public static SmtpSettings encryptEmailSetting(SmtpSettings decryptedSetting) {
1222     if (Fernet.getInstance().isKeyDefined()) {
1223       String encryptedPwd = Fernet.getInstance().encryptIfApplies(decryptedSetting.getPassword());
1224       return decryptedSetting.withPassword(encryptedPwd);
...
1229   public static SmtpSettings decryptEmailSetting(SmtpSettings encryptedSetting) {
1230     if (Fernet.getInstance().isKeyDefined() && Fernet.isTokenized(encryptedSetting.getPassword())) {
1231       String decryptedPassword = Fernet.getInstance().decrypt(encryptedSetting.getPassword());   // 예외
```

```java
767   private void preserveEmailSettings(Settings updated, Settings stored) {
768     if (hasStoredEmailSettings(updated, stored)) {
769       SmtpSettings original =
770           decryptEmailSetting(JsonUtils.convertValue(stored.getConfigValue(), SmtpSettings.class));   // 예외 미처리
```

### openmetadata-service/src/main/java/org/openmetadata/service/resources/settings/SettingsCache.java

- 종류: 설정 캐시
- 역할: 설정을 로드해 캐시하고 없으면 기본값을 만든다.
- 입력: 설정 이름
- 동작: `fetch` 의 EMAIL_CONFIGURATION 분기가 `getEmailConfigInternal` 결과가 `null` 이면 `getDefaultSmtpSettings()` 를 돌려준다.
- 출력: `Settings`
- 이슈 관계: 증상("이메일 설정이 꺼진 기본값으로 보임")이 나타나는 곳. 직접 고칠 필요는 없다.

```java
789         case EMAIL_CONFIGURATION -> {
790           fetchedSettings = Entity.getSystemRepository().getEmailConfigInternal();
791           if (fetchedSettings == null) {
792             return new Settings()
793                 .withConfigType(EMAIL_CONFIGURATION)
794                 .withConfigValue(getDefaultSmtpSettings());
```

### openmetadata-service/src/main/java/org/openmetadata/service/config/source/SettingsSecrets.java

- 종류: 유틸(설정 비밀값 처리)
- 역할: 설정의 비밀값 마스킹·복원·암호화·복호화와, 클라이언트가 보낸 암호화 값 거절 검사를 제공한다.
- 입력: `SettingsType`, 설정 객체
- 동작: `rejectForeignEncryptedSecrets` 가 `fernet:` 토큰이 저장된 값과 다르면 `BadRequestException("... cannot be set to an encrypted value")` 를 던진다. `pointersOf` 는 `DualSourceSetting` 에 든 타입(EMAIL_CONFIGURATION 포함)의 비밀 필드 포인터를 찾는다.
- 출력: 예외 또는 변경된 객체
- 이슈 관계: 기대 동작("저장 거절하고 이유를 알림")과 같은 검사가 이미 인증 설정에 있다. 이메일에 재사용할 수 있는 후보다. 다만 재사용하려면 호출 시점이 비교 대상인 저장된 평문 비밀번호를 받을 수 있어야 한다(추정).

```java
132   public static void rejectForeignEncryptedSecrets(
133       SettingsType settingsType, Object updated, Object original) {
...
140       if (sent instanceof String token && Fernet.isTokenized(token)) {
...
147         if (!token.equals(held)) {
148           throw new BadRequestException(
149               String.format("%s cannot be set to an encrypted value", pointer));
```

### openmetadata-service/src/main/java/org/openmetadata/service/resources/system/SystemResource.java

- 종류: REST 리소스
- 역할: 설정 저장 API 와 보안 설정 패치 API.
- 입력: 설정 저장 요청
- 동작: `createOrUpdateSetting` 이 `systemRepository.createOrUpdate` 를 부른다(`:819`, `:863`). `preserveMaskedSecuritySecrets` 에서만 `rejectForeignEncryptedSecrets` 를 부른다(`:1475`).
- 출력: HTTP 응답
- 이슈 관계: 이메일 저장은 이 리소스를 거치지만 거절 검사는 없다. 검사를 리소스에 넣으면 `SettingsSourceService`, 패치 경로 등 다른 저장 경로가 빠지므로 저장소 쪽(모든 쓰기가 지나는 `prepareSettingForUpdate`)이 더 안전하다.

### openmetadata-service/src/main/java/org/openmetadata/service/util/email/EmailUtil.java

- 종류: 유틸(메일 발송)
- 역할: 설정에 따라 메일을 만들고 보낸다.
- 입력: `SettingsCache.getSetting(EMAIL_CONFIGURATION, SmtpSettings.class)` (`:396`)
- 이슈 관계: 설정을 읽는 쪽. 기본값으로 바뀌면 `getEnableSmtpServer()` 가 거짓이라 메일이 발송되지 않는다. 고칠 필요는 없다.

## 추가로 확인할 점

- 거절 검사가 호출되는 모든 쓰기 경로를 확인하지 못했다. `createOrUpdate`, `patchSetting`, `patchSettingItem`, `replaceSettingIfCurrent`, 배포 설정 병합(`prepareReconciled`), `OpenMetadataOperations`(`:657`)가 모두 `prepareSettingForUpdate` 로 모이는 것은 확인했다. 병합 경로에서 환경 변수로 들어온 `fernet:` 값을 거절해야 하는지는 정해야 한다.
- 이미 저장된 평문 `fernet:...` 값에서 복구할 때 어떤 동작이 맞는지(저장된 값을 버리고 새 비밀번호로 덮어쓰기, 또는 복호화 실패를 로그만 남기고 계속)는 기대 결과 문장만으로는 정할 수 없다.
- 서버가 만든 토큰을 그대로 돌려보내는 저장("이미 암호화되어 저장된 비밀번호를 그대로 둔 저장")을 구분하는 방법은 `stored` 와 같은 값인지 비교하는 것으로 추정한다. 이 비교는 `rejectForeignEncryptedSecrets` 와 같은 방식이다. 이메일 응답은 항상 `PASSWORD_MASK` 로 마스킹되므로 클라이언트가 실제 토큰을 보내는 경우가 있는지는 확인하지 못했다.
- 기존 테스트 `SystemRepositorySecuritySettingsTest.java` 가 이메일 설정 케이스를 갖고 있는지 열어 보지 않았다.

## 참고 파일

- openmetadata-service/src/main/java/org/openmetadata/service/jdbi3/SystemRepository.java: 이메일 설정 저장·복호화와 `preserveEmailSettings`, `prepareSettingForUpdate`
- openmetadata-service/src/main/java/org/openmetadata/service/fernet/Fernet.java: 접두사 판정과 `encryptIfApplies`, `decrypt`
- openmetadata-service/src/main/java/org/openmetadata/service/config/source/SettingsSecrets.java: 인증 설정용 `rejectForeignEncryptedSecrets` 와 비밀값 마스킹 도구
- openmetadata-service/src/main/java/org/openmetadata/service/resources/system/SystemResource.java: 설정 저장 API 와 인증 설정의 거절 검사 호출부
- openmetadata-service/src/main/java/org/openmetadata/service/resources/settings/SettingsCache.java: 읽기 실패 시 기본 SMTP 설정으로 대체하는 곳
- openmetadata-service/src/main/java/org/openmetadata/service/util/email/EmailUtil.java: 설정을 읽어 메일을 발송하는 쪽
- openmetadata-service/src/main/java/org/openmetadata/service/config/source/SettingsSourceService.java: 배포 설정 병합이 `replaceSettingIfCurrent` 를 부르는 곳
- openmetadata-service/src/test/java/org/openmetadata/service/jdbi3/SystemRepositorySecuritySettingsTest.java: 설정 비밀값 관련 기존 테스트
