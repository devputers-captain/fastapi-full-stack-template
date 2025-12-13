import { Button as ChakraButton } from "@chakra-ui/react"
import type { ComponentProps } from "react"

export type ButtonProps = ComponentProps<typeof ChakraButton>

export function Button(props: ButtonProps) {
  return <ChakraButton {...props} />
}
