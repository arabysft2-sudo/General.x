// scenes/props/pistol.js — Gavrilo Princip's vintage pistol (1914).
// Simple L-shape: dark steel barrel + wooden grip. Origin at the grip (where the hand holds it).
// Follows the near hand when no track is present (template fallback).
import * as THREE from '../../../cartoon/engine/three.js';
import { outline } from '../../../cartoon/engine/shade.js';

export async function build(params = {}) {
  const root = new THREE.Group(); root.name = 'prop.pistol';
  const steel = new THREE.MeshStandardMaterial({ color: 0x2a2c30, roughness: 0.45, metalness: 0.7 });
  const wood = new THREE.MeshStandardMaterial({ color: 0x5a3a22, roughness: 0.7, metalness: 0.1 });
  // barrel: horizontal, points +Z out of the face (character space)
  const barrel = new THREE.Mesh(new THREE.BoxGeometry(0.09, 0.09, 0.42), steel);
  barrel.position.set(0, 0.02, 0.16); outline(barrel, { width: 0.02, color: 0x1a1a1a }); root.add(barrel);
  // grip: angled down-back from the barrel
  const grip = new THREE.Mesh(new THREE.BoxGeometry(0.1, 0.24, 0.12), wood);
  grip.position.set(0, -0.11, -0.02); grip.rotation.x = 0.25; outline(grip, { width: 0.02, color: 0x1a1a1a }); root.add(grip);
  // trigger guard: small torus
  const guard = new THREE.Mesh(new THREE.TorusGeometry(0.05, 0.012, 8, 16), steel);
  guard.position.set(0, -0.05, 0.08); root.add(guard);
  root.userData = { kind: 'pistol' };
  return root;
}

export function update(frame, ctx) {
  const { limbsTrack } = ctx.root.userData;
  const hand = limbsTrack?.keys?.[String(frame)]?.hands?.near;
  ctx.root.visible = !!hand;
  if (hand) ctx.root.position.set(hand[0], hand[1], hand[2]);
}
