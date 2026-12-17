// Synthetic fixtures only. The verifier gets the public key separately.
import assert from 'node:assert/strict'
import { createHash, generateKeyPairSync, randomBytes, sign, verify } from 'node:crypto'
import { writeFileSync } from 'node:fs'
import { SdJwtInstance } from '@sd-jwt/core'
import { SignJWT } from 'jose'

const issuer = 'https://school.example'
const subject = 'https://school.example/learners/42'
const skill = 'Spreadsheet basics'
const { publicKey, privateKey } = generateKeyPairSync('rsa', { modulusLength: 2048 })
writeFileSync('issuer.pem', publicKey.export({ type: 'spki', format: 'pem' }))

const badge = {
  '@context': ['https://www.w3.org/ns/credentials/v2',
    'https://purl.imsglobal.org/spec/ob/v3p0/context-3.0.3.json'],
  id: issuer + '/awards/7',
  type: ['VerifiableCredential', 'OpenBadgeCredential'],
  issuer: { id: issuer, type: ['Profile'], name: 'Example School' },
  validFrom: '2025-01-01T00:00:00Z',
  credentialSubject: {
    id: subject, type: ['AchievementSubject'],
    achievement: {
      id: issuer + '/courses/7', type: ['Achievement'], name: skill,
      description: 'Passed the practical spreadsheet assessment.',
      criteria: { narrative: 'Calculate totals and correct a broken formula.' },
    },
  },
}
const compact = await new SignJWT(badge)
  .setProtectedHeader({ alg: 'RS256', typ: 'JWT', jwk: publicKey.export({ format: 'jwk' }) })
  .setIssuer(issuer).setSubject(subject).setJti(badge.id).setNotBefore(Date.parse(badge.validFrom) / 1000)
  .sign(privateKey)
writeFileSync('badge.jwt', compact)

// A separate RFC 9901 example. Only the issuer chooses which fields can be hidden.
const hasher = (data, alg) => {
  assert.equal(alg, 'sha-256')
  return createHash('sha256').update(data).digest()
}
const school = new SdJwtInstance({
  hasher, hashAlg: 'sha-256', signAlg: 'RS256',
  signer: data => sign('sha256', Buffer.from(data), privateKey).toString('base64url'),
  saltGenerator: () => randomBytes(16).toString('base64url'),
})
const full = await school.issue(
  { iss: issuer, sub: subject, skill, passed: true, score: 92, email: 'learner@example.org' },
  { _sd: ['passed', 'score', 'email'] },
)
const wallet = new SdJwtInstance({ hasher })
const employer = new SdJwtInstance({
  hasher,
  verifier: (data, signature) =>
    verify('sha256', Buffer.from(data), publicKey, Buffer.from(signature, 'base64url')),
})
const selected = await wallet.present(full, { passed: true })
const expected = { iss: issuer, sub: subject, skill, passed: true }
assert.deepEqual((await employer.verify(selected)).payload, expected)
const all = (await employer.verify(full)).payload
assert.equal(all.score, 92)
assert.equal(all.email, 'learner@example.org')
const minimal = await wallet.present(full, {})
assert.equal((await employer.verify(minimal)).payload.passed, undefined)
await assert.rejects(() => employer.verify(minimal, { requiredClaimKeys: ['passed'] }),
  /Missing required claim keys: passed/)
await assert.rejects(() => employer.verify(selected, { keyBindingNonce: 'fixture-challenge' }),
  /Key Binding JWT not exist/)
assert.equal(selected.split('~')[0], minimal.split('~')[0])
const [jwt, disclosure, end] = selected.split('~')
assert.equal(end, '')
const [salt, field, value] = JSON.parse(Buffer.from(disclosure, 'base64url'))
assert.equal(field, 'passed')
assert.equal(value, true)
const changed = Buffer.from(JSON.stringify([salt, field, false])).toString('base64url')
await assert.rejects(() => employer.verify(jwt + '~' + changed + '~'))
writeFileSync('pass.sd-jwt', selected)
console.log('SD-JWT checks passed. Hidden score and email, visible subject, reusable issuer JWT.')
